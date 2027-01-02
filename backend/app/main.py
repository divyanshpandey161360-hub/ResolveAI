
from fastapi import FastAPI, HTTPException
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware

from app.schemas.ticket_request import TicketCreateRequest
from app.auth.security import require_support_user

from app.database.ticket_repository import (
    create_ticket,
    get_ticket_by_id,
    get_all_tickets
)

from app.agents.workflow import resolveai_graph
from langgraph.types import Command

from app.schemas.review_request import TicketReviewRequest
from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.database.mongo import users_collection

from app.auth.security import (
    verify_password,
    create_access_token,
)
KNOWLEDGE_BASE_DIR = (
    Path(__file__).resolve().parent.parent / "knowledge_base"
)

# STEP 1: Create FastAPI application

app = FastAPI(
    title="ResolveAI API",
    description="AI-powered customer support and ticket management system",
    version="1.0.0"
)


# STEP 2: Configure CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://resolve-ai-sooty-ten.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# STEP 3: Home endpoint

@app.get("/")
def home():

    return {
        "message": "Welcome to ResolveAI API",
        "status": "running"
    }


# STEP 4: Health-check endpoint

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "ResolveAI"
    }

# POST: Administrator / support employee login

@app.post("/auth/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    # Find user in MongoDB
    user = users_collection.find_one({
        "username": form_data.username.lower()
    })

    # Verify username and password
    if not user or not verify_password(
        form_data.password,
        user["password_hash"]
    ):

        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # Check whether account is active
    if not user.get("is_active", True):

        raise HTTPException(
            status_code=403,
            detail="Account is disabled"
        )

    # Generate access token
    access_token = create_access_token({
        "sub": user["username"],
        "role": user["role"]
    })

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



# STEP 5: Submit a customer ticket

@app.post("/tickets")
def submit_ticket(request: TicketCreateRequest):

    # Create the initial LangGraph State
    initial_state = {

        "ticket": request.ticket,

        "classification": None,

        "escalation_required": False,

        "response": None,

        "sources": [],

        "status": "received",

        "human_review_decision": None,

        "human_review_note": None

    }


    # Create the ticket in MongoDB
    ticket_id = create_ticket(initial_state)


    # Add the generated ticket ID to LangGraph State
    initial_state["ticket_id"] = ticket_id


    # Use the same ID for LangGraph checkpointing
    config = {

        "configurable": {

            "thread_id": ticket_id

        }

    }


    # Execute the complete LangGraph workflow
    final_state = resolveai_graph.invoke(
        initial_state,
        config=config
    )


    # Check whether the graph is waiting for human review
    interrupts = final_state.get("__interrupt__", [])

    review_required = bool(interrupts)

    review_request = None

    if review_required:
        review_request = interrupts[0].value


    # Retrieve the final ticket record from MongoDB
    saved_ticket = get_ticket_by_id(ticket_id)

    if saved_ticket is None:
        raise RuntimeError("Ticket could not be retrieved from MongoDB")


    # Return the result to the frontend
    return {

        "ticket_id": saved_ticket["ticket_id"],

        "ticket": saved_ticket["ticket"],

        "classification": saved_ticket["classification"],

        "escalation_required": saved_ticket["escalation_required"],

        "status": saved_ticket["status"],

        "response": saved_ticket["response"],

        "sources": saved_ticket["sources"],

        "review_required": review_required,

        "review_request": review_request

    }
    

# GET: Retrieve all customer tickets

@app.get("/tickets")
def list_tickets(current_user: dict = Depends(require_support_user)):

    # Retrieve all tickets from MongoDB
    tickets = get_all_tickets()

    # Return the tickets as JSON
    return {
        "total": len(tickets),
        "tickets": tickets
    }

# GET: Retrieve one customer ticket using its ID

@app.get("/tickets/{ticket_id}")
def read_ticket(
    ticket_id: str,
    current_user: dict = Depends(require_support_user)
):

    # Retrieve the requested ticket from MongoDB
    ticket = get_ticket_by_id(ticket_id)

    # Check whether the ticket exists
    if ticket is None:

        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    # Return the ticket information
    return ticket


# POST: Accept or dismiss a human escalation

@app.post("/tickets/{ticket_id}/review")
def review_ticket(
    ticket_id: str,
    request: TicketReviewRequest,
    current_user: dict = Depends(require_support_user)
):

    # STEP 1: Retrieve the ticket from MongoDB
    ticket = get_ticket_by_id(ticket_id)


    # STEP 2: Verify that the ticket exists
    if ticket is None:

        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )


    # STEP 3: Verify that the ticket is awaiting review
    if ticket["status"] != "awaiting_human_review":

        raise HTTPException(
            status_code=409,
            detail="Ticket is not awaiting human review"
        )


    # STEP 4: Prepare the human decision
    human_decision = {

        "decision": request.decision,

        "note": request.note

    }


    # STEP 5: Identify the paused LangGraph workflow
    config = {

        "configurable": {

            "thread_id": ticket_id

        }

    }


    # STEP 6: Resume the interrupted workflow
    try:

        resolveai_graph.invoke(

            Command(resume=human_decision),

            config=config

        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=f"Failed to resume workflow: {exc}"
        ) from exc


    # STEP 7: Retrieve the updated MongoDB record
    updated_ticket = get_ticket_by_id(ticket_id)


    # STEP 8: Return the updated ticket
    return {

        "message": "Human review completed successfully",

        "ticket_id": updated_ticket["ticket_id"],

        "human_review_decision": updated_ticket["human_review_decision"],

        "human_review_note": updated_ticket["human_review_note"],

        "status": updated_ticket["status"]

    }
# GET: Retrieve logged-in support user's profile

@app.get("/auth/me")
def get_my_profile(
    current_user: dict = Depends(require_support_user)
):

    return {
        "username": current_user.get("username"),
        "role": current_user.get("role"),
        "is_active": current_user.get("is_active", True)
    }


# GET: Retrieve knowledge-base documents

@app.get("/knowledge-base")
def get_knowledge_base(
    current_user: dict = Depends(require_support_user)
):

    if not KNOWLEDGE_BASE_DIR.exists():
        raise HTTPException(
            status_code=500,
            detail="Knowledge base directory not found"
        )

    documents = []

    for file_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.txt")):

        content = file_path.read_text(encoding="utf-8").strip()

        if not content:
            continue

        documents.append({
            "filename": file_path.name,
            "title": file_path.stem.replace("_", " ").title(),
            "content": content
        })

    return {
        "total": len(documents),
        "documents": documents
    }
