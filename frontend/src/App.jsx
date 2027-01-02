
import { useCallback, useEffect, useMemo, useState } from "react";
import {
  ArrowUpRight,
  Bell,
  CheckCircle2,
  ChevronDown,
  CircleAlert,
  Clock3,
  Filter,
  Inbox,
  LayoutDashboard,
  ListTodo,
  MessageSquareText,
  Plus,
  RefreshCw,
  Search,
  ShieldCheck,
  Sparkles,
  Ticket,
  X,
  Zap,
} from "lucide-react";
import "./App.css";

const API = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

const formatDate = (value) => {
  if (!value) return "—";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "—";
  return date.toLocaleDateString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric",
  });
};

const statusLabel = (status) => {
  const labels = {
    received: "Received",
    classified: "Classified",
    awaiting_human_review: "Needs review",
    response_generated: "Response ready",
    escalation_accepted: "Escalation accepted",
    escalation_dismissed: "Escalation dismissed",
  };
  return labels[status] || status?.replaceAll("_", " ") || "Unknown";
};

const priorityClass = (priority) =>
  ["critical", "high", "medium", "low"].includes(priority?.toLowerCase())
    ? priority.toLowerCase()
    : "low";

function App() {
  const [tickets, setTickets] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [activeView, setActiveView] = useState("overview");
  const [selectedTicketId, setSelectedTicketId] = useState(null);
  const [showNewTicket, setShowNewTicket] = useState(false);
  const [newTicket, setNewTicket] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [reviewNote, setReviewNote] = useState("");
  const [reviewing, setReviewing] = useState(false);
  const [notice, setNotice] = useState("");
  const [refreshing, setRefreshing] = useState(false);

const [token, setToken] = useState(
  () => sessionStorage.getItem("resolveai_token") || ""
);

const [loginUsername, setLoginUsername] = useState("");
const [loginPassword, setLoginPassword] = useState("");
const [loginError, setLoginError] = useState("");
const [loggingIn, setLoggingIn] = useState(false);
const [profile, setProfile] = useState(null);
const [showProfileMenu, setShowProfileMenu] = useState(false);
const [showWorkspaceMenu, setShowWorkspaceMenu] = useState(false);
const [showNotifications, setShowNotifications] = useState(false);
const [knowledgeDocuments, setKnowledgeDocuments] = useState([]);
const [knowledgeLoading, setKnowledgeLoading] = useState(false);
const [knowledgeError, setKnowledgeError] = useState("");
const [knowledgeSearch, setKnowledgeSearch] = useState("");
const [selectedDocument, setSelectedDocument] = useState(null);



const loadTickets = useCallback(async () => {
  if (!token) return;

  try {
    const response = await fetch(`${API}/tickets`, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });

    if (response.status === 401) {
      sessionStorage.removeItem("resolveai_token");
      setToken("");
      throw new Error("Session expired. Please log in again.");
    }

    if (!response.ok) {
      throw new Error(`Unable to load tickets (${response.status})`);
    }

    const data = await response.json();

    setError("");
    setTickets(Array.isArray(data.tickets) ? data.tickets : []);

  } catch (err) {
    setError(err.message || "Could not connect to backend.");
  } finally {
    setLoading(false);
    setRefreshing(false);
  }
}, [token]);

  useEffect(() => {
  if (!token) return;

  let ignore = false;

  async function fetchTickets() {
    try {
      const response = await fetch(`${API}/tickets`, {
        headers: {
          Authorization: `Bearer ${token}`
        }
      });

      if (response.status === 401) {
        sessionStorage.removeItem("resolveai_token");

        if (!ignore) {
          setToken("");
        }

        throw new Error("Session expired. Please log in again.");
      }

      if (!response.ok) {
        throw new Error(`Unable to load tickets (${response.status})`);
      }

      const data = await response.json();

      if (!ignore) {
        setError("");
        setTickets(Array.isArray(data.tickets) ? data.tickets : []);
      }

    } catch (err) {
      if (!ignore) {
        setError(err.message || "Could not connect to backend.");
      }
    } finally {
      if (!ignore) {
        setLoading(false);
        setRefreshing(false);
      }
    }
  }

  fetchTickets();

  return () => {
    ignore = true;
  };
}, [token]);

  useEffect(() => {
    if (!notice) return;
    const timer = setTimeout(() => setNotice(""), 4000);
    return () => clearTimeout(timer);
  }, [notice]);
  useEffect(() => {
  if (!token) return;

  let ignore = false;

  async function fetchProfile() {
    try {
      const response = await fetch(`${API}/auth/me`, {
        headers: {
          Authorization: `Bearer ${token}`
        }
      });

      if (!response.ok) {
        throw new Error("Unable to fetch profile");
      }

      const data = await response.json();

      if (!ignore) {
        setProfile(data);
      }

    } catch (error) {
      if (!ignore) {
        console.error("Profile loading failed:", error);
      }
    }
  }

  fetchProfile();

  return () => {
    ignore = true;
  };

}, [token]);

  const selectedTicket = useMemo(
    () => tickets.find((ticket) => ticket.ticket_id === selectedTicketId),
    [tickets, selectedTicketId]
  );

  const stats = useMemo(() => ({
    total: tickets.length,
    review: tickets.filter(
      (ticket) => ticket.status === "awaiting_human_review"
    ).length,
    responseReady: tickets.filter(
      (ticket) => ticket.status === "response_generated"
    ).length,
    critical: tickets.filter(
      (ticket) => ticket.classification?.priority === "critical"
    ).length,
  }), [tickets]);
  const pendingNotifications = tickets
  .filter((ticket) => ticket.status === "awaiting_human_review")
  .sort(
    (a, b) =>
      new Date(b.created_at || 0) - new Date(a.created_at || 0)
  )
  .slice(0, 5);

  const filteredTickets = useMemo(() => {
    let result = [...tickets];

    if (activeView === "review") {
      result = result.filter(
        (ticket) => ticket.status === "awaiting_human_review"
      );
    }
    if (activeView === "responses") {
  result = result.filter(
    (ticket) => Boolean(ticket.response?.trim())
  );
}
if (activeView === "critical") {
  result = result.filter(
    (ticket) => ticket.classification?.priority === "critical"
  );
}

    const term = query.trim().toLowerCase();

    if (term) {
      result = result.filter((ticket) =>
        [
          ticket.ticket_id,
          ticket.ticket,
          ticket.classification?.category,
          ticket.classification?.priority,
          ticket.classification?.issue_summary,
          ticket.status,
        ]
          .filter(Boolean)
          .some((value) => String(value).toLowerCase().includes(term))
      );
    }

    return result.sort(
      (a, b) => new Date(b.created_at || 0) - new Date(a.created_at || 0)
    );
  }, [tickets, activeView, query]);
  const filteredKnowledgeDocuments = useMemo(() => {
  const term = knowledgeSearch.trim().toLowerCase();

  if (!term) return knowledgeDocuments;

  return knowledgeDocuments.filter((document) =>
    [
      document.title,
      document.filename,
      document.content
    ].some((value) =>
      String(value || "").toLowerCase().includes(term)
    )
  );
}, [knowledgeDocuments, knowledgeSearch]);

const handleLogin = async (event) => {
  event.preventDefault();

  setLoggingIn(true);
  setLoginError("");

  try {
    const body = new URLSearchParams();

    body.append("username", loginUsername);
    body.append("password", loginPassword);

    const response = await fetch(`${API}/auth/token`, {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded"
      },
      body: body.toString()
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Login failed.");
    }

    sessionStorage.setItem("resolveai_token", data.access_token);

    setToken(data.access_token);
    setLoginPassword("");

  } catch (err) {
    setLoginError(err.message);
  } finally {
    setLoggingIn(false);
  }
};

const handleLogout = () => {
  sessionStorage.removeItem("resolveai_token");
  setToken("");
  setTickets([]);
  setSelectedTicketId(null);
  setActiveView("overview");
};
const loadKnowledgeBase = async () => {
  setKnowledgeLoading(true);
  setKnowledgeError("");

  try {
    const response = await fetch(`${API}/knowledge-base`, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });

    if (response.status === 401) {
      sessionStorage.removeItem("resolveai_token");
      setToken("");
      throw new Error("Session expired. Please log in again.");
    }

    if (!response.ok) {
      throw new Error("Unable to load knowledge-base documents.");
    }

    const data = await response.json();

    setKnowledgeDocuments(data.documents || []);
    setSelectedDocument(null);

  } catch (err) {
    setKnowledgeError(err.message || "Could not load documents.");
  } finally {
    setKnowledgeLoading(false);
  }
};


  const handleCreateTicket = async (event) => {
    event.preventDefault();
    if (newTicket.trim().length < 10) return;

    setSubmitting(true);
    setError("");

    try {
      const response = await fetch(`${API}/tickets`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ticket: newTicket.trim() }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Ticket submission failed.");
      }

      setShowNewTicket(false);
      setNewTicket("");
      setSelectedTicketId(data.ticket_id);
      setActiveView("tickets");

      setNotice(
        data.review_required
          ? "Ticket submitted and sent for human review."
          : "Ticket submitted and AI response generated."
      );

      await loadTickets();
    } catch (err) {
      setError(err.message || "Could not submit the ticket.");
    } finally {
      setSubmitting(false);
    }
  };

  const handleReview = async (decision) => {
    if (!selectedTicket) return;

    setReviewing(true);
    setError("");

    try {
      const response = await fetch(
        `${API}/tickets/${selectedTicket.ticket_id}/review`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`
            },
          body: JSON.stringify({
            decision,
            note: reviewNote.trim(),
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Review submission failed.");
      }

      setReviewNote("");
      setNotice(
        decision === "accepted"
          ? "Escalation accepted successfully."
          : "Escalation dismissed successfully."
      );

      await loadTickets();
    } catch (err) {
      setError(err.message || "Could not submit the review.");
    } finally {
      setReviewing(false);
    }
  };

  const openView = (view) => {
    setActiveView(view);
    setQuery("");
    setSelectedTicketId(null);
  };

if (!token) {
  return (
    <div className="login-screen">
      <div className="login-card">

        <div className="brand login-brand">
          <div className="brand-mark">
            <Sparkles size={22} />
          </div>
          <div>
            <div className="brand-name">
              resolve<span>ai</span>
            </div>
            <div className="brand-caption">
              SUPPORT INTELLIGENCE
            </div>
          </div>
        </div>

        <h1>Welcome back</h1>

        <p className="login-description">
          Sign in to access your ResolveAI support dashboard.
        </p>

        <form onSubmit={handleLogin}>

          <label>USERNAME</label>

          <input
            type="text"
            value={loginUsername}
            onChange={(e) => setLoginUsername(e.target.value)}
            placeholder="Enter your username"
            autoComplete="username"
            required
          />

          <label>PASSWORD</label>

          <input
            type="password"
            value={loginPassword}
            onChange={(e) => setLoginPassword(e.target.value)}
            placeholder="Enter your password"
            autoComplete="current-password"
            required
          />

          {loginError && (
            <div className="login-error">
              {loginError}
            </div>
          )}

          <button
            className="primary-button login-submit"
            type="submit"
            disabled={loggingIn}
          >
            {loggingIn ? "Signing in..." : "Sign in"}
          </button>

        </form>

        <div className="login-footer">
          Secure staff access · ResolveAI
        </div>

      </div>
    </div>
  );
}


  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark"><Sparkles size={21} /></div>
          <div>
            <div className="brand-name">resolve<span>ai</span></div>
            <div className="brand-caption">SUPPORT INTELLIGENCE</div>
          </div>
        </div>

        <div className="workspace-container">
  <button
    className="workspace-switch"
    onClick={() => setShowWorkspaceMenu(!showWorkspaceMenu)}
    aria-expanded={showWorkspaceMenu}
  >
    <div className="workspace-icon">N</div>

    <div className="workspace-copy">
      <strong>Northstar Store</strong>
      <span>Workspace</span>
    </div>

    <ChevronDown size={16} />
  </button>

  {showWorkspaceMenu && (
    <div className="workspace-menu">
      <div className="workspace-menu-heading">
        <div className="workspace-icon">N</div>
        <div>
          <strong>Northstar Store</strong>
          <span>Active workspace</span>
        </div>
      </div>

      <div className="workspace-menu-details">
        <div>
          <span>Workspace type</span>
          <strong>Customer Support</strong>
        </div>

        <div>
          <span>AI ticket processing</span>
          <strong className="workspace-enabled">Enabled</strong>
        </div>

        <div>
          <span>Knowledge-base documents</span>
          <strong>4 documents</strong>
        </div>

        <div>
          <span>Workspace status</span>
          <strong className="workspace-enabled">Active</strong>
        </div>
      </div>

      <div className="workspace-menu-footer">
        ResolveAI · Support Intelligence
      </div>
    </div>
  )}
</div>

        <div className="nav-section-label">WORKSPACE</div>
        <nav className="main-nav">
          <button
            className={activeView === "overview" ? "nav-item active" : "nav-item"}
            onClick={() => openView("overview")}
          >
            <LayoutDashboard size={18} /> Overview
          </button>
          <button
            className={activeView === "tickets" ? "nav-item active" : "nav-item"}
            onClick={() => openView("tickets")}
          >
            <Ticket size={18} /> All tickets
            <span className="nav-count">{tickets.length}</span>
          </button>
          <button
            className={activeView === "review" ? "nav-item active" : "nav-item"}
            onClick={() => openView("review")}
          >
            <ListTodo size={18} /> Review queue
            {stats.review > 0 && <span className="nav-count alert-count">{stats.review}</span>}
          </button>
        </nav>

        <div className="nav-section-label second-label">TOOLS</div>
        <div className="main-nav">
  <button
    className={activeView === "responses" ? "nav-item active" : "nav-item"}
    onClick={() => openView("responses")}
  >
    <MessageSquareText size={18} />
    AI responses
    <span className="nav-count">
      {tickets.filter((ticket) => Boolean(ticket.response)).length}
    </span>
  </button>

    <button
  className={activeView === "knowledge" ? "nav-item active" : "nav-item"}
  onClick={() => {
  openView("knowledge");
  loadKnowledgeBase();
}}
>
  <ShieldCheck size={18} />
  Knowledge base
  <span className="nav-count">4</span>
</button>

</div>

        <div className="sidebar-bottom">
          <div className="system-status">
            <span className="online-dot" />
            <div>
              <strong>System operational</strong>
              <span>ResolveAI API connected</span>
            </div>
          </div>
         <div className="profile-container">
  <button
    className="profile profile-button"
    onClick={() => setShowProfileMenu(!showProfileMenu)}
  >
    <div className="avatar">
      {profile?.username?.slice(0, 2).toUpperCase() || "DP"}
    </div>

    <div className="profile-copy">
      <strong>{profile?.username || "Loading profile..."}</strong>
      <span>{profile?.role || "Support user"}</span>
    </div>

    <ChevronDown size={16} />
  </button>

  {showProfileMenu && (
    <div className="profile-menu">
      <div className="profile-menu-heading">
        <strong>{profile?.username}</strong>
        <span>{profile?.role === "admin" ? "Administrator" : profile?.role}</span>
      </div>

      <div className="profile-menu-status">
        Account status: {profile?.is_active ? "Active" : "Inactive"}
      </div>

      <button
        className="profile-logout"
        onClick={handleLogout}
      >
        Log out
      </button>
    </div>
  )}
</div>
        </div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span>{" "}
            {activeView === "review"
              ? "Review queue"
              : activeView === "tickets"
                ? "All tickets"
                : activeView === "responses"
                  ? "AI Responses"
                  :activeView === "knowledge"
                    ? "Knowledge Base"
                    : activeView === "critical"
                      ? "Critical Priority"
                      : "Overview"}
          </div>
          <div className="topbar-actions">
            <div className="api-indicator"><span /> API connected</div>
            <button
              className="icon-button"
              aria-label="Refresh tickets"
              onClick={() => {
                setRefreshing(true);
                loadTickets();
              }}
              title="Refresh tickets"
            >
              <RefreshCw size={17} className={refreshing ? "spin" : ""} />
            </button>
            <div className="notification-container">
  <button
    className="icon-button notification-button"
    aria-label="Notifications"
    aria-expanded={showNotifications}
    onClick={() => setShowNotifications(!showNotifications)}
    title="Notifications"
  >
    <Bell size={18} />
    {stats.review > 0 && <i />}
  </button>

  {showNotifications && (
    <div className="notification-menu">
      <div className="notification-menu-header">
        <div>
          <strong>Notifications</strong>
          <span>{stats.review} pending reviews</span>
        </div>

        <button
          className="notification-close"
          onClick={() => setShowNotifications(false)}
        >
          <X size={17} />
        </button>
      </div>

      {pendingNotifications.length === 0 ? (
        <div className="notification-empty">
          <CheckCircle2 size={22} />
          <strong>You're all caught up!</strong>
          <span>No tickets are awaiting human review.</span>
        </div>
      ) : (
        <div className="notification-list">
          {pendingNotifications.map((ticket) => (
            <button
              key={ticket.ticket_id}
              className="notification-item"
              onClick={() => {
                setActiveView("review");
                setQuery("");
                setSelectedTicketId(ticket.ticket_id);
                setReviewNote("");
                setShowNotifications(false);
              }}
            >
              <div className="notification-item-top">
                <span className="notification-label">
                  Human review required
                </span>

                <span>{formatDate(ticket.created_at)}</span>
              </div>

              <strong>
                {ticket.classification?.issue_summary || ticket.ticket}
              </strong>

              <span className="notification-ticket">
                #{ticket.ticket_id.slice(0, 8).toUpperCase()}
              </span>
            </button>
          ))}
        </div>
      )}

      {stats.review > 5 && (
        <button
          className="notification-footer"
          onClick={() => {
            openView("review");
            setShowNotifications(false);
          }}
        >
          View all pending reviews
        </button>
      )}
    </div>
  )}
</div>
            <button className="logout-button" onClick={handleLogout}>
              Log out
            </button>
            <div className="top-avatar">
            {profile?.username?.slice(0, 2).toUpperCase() || "DP"}
          </div>
          </div>
        </header>

        <div className="page-content">
          <div className="page-heading">
            <div>
              <div className="eyebrow"><Zap size={13} /> AI-POWERED CUSTOMER OPERATIONS</div>
              <h1>
                {activeView === "review"
                  ? "Review queue"
                  : activeView === "tickets"
                    ? "All tickets"
                    : activeView === "responses"
                      ? "AI Responses"
                      : activeView === "knowledge"
                        ? "Knowledge Base"

                        : activeView === "critical"
                          ? "Critical Priority Tickets"
                          : "Support overview"}
                </h1>
              <p>
                {activeView === "review"
                  ? "Review escalated tickets and make support decisions."
                  : activeView === "responses"
                    ? "Explore AI-generated customer responses and their supporting sources."
                    : activeView === "knowledge"
                      ? "Browse and inspect the policy documents used by ResolveAI."
                      : activeView === "critical"
                        ? "Review customer tickets classified as critical priority."
                        : "Monitor customer conversations, AI triage and support activity."}
              </p>
            </div>
            <button className="primary-button" onClick={() => setShowNewTicket(true)}>
              <Plus size={17} /> New ticket
            </button>
          </div>

          {error && (
            <div className="error-banner">
              <CircleAlert size={17} />
              <span>{error}</span>
              <button onClick={() => {
                setLoading(true);
                loadTickets();
              }}><RefreshCw size={15} /> Retry</button>
            </div>
          )}

          {activeView === "overview" && (
            <section className="stats-grid">
              <StatCard
  title="Total tickets"
  value={stats.total}
  description="All recorded customer tickets"
  icon={<Inbox size={19} />}
  tone="blue"
  onClick={() => openView("tickets")}
/>

<StatCard
  title="Awaiting review"
  value={stats.review}
  description="Require human attention"
  icon={<Clock3 size={19} />}
  tone="amber"
  onClick={() => openView("review")}
/>

<StatCard
  title="AI responses ready"
  value={stats.responseReady}
  description="Response generated by ResolveAI"
  icon={<Sparkles size={19} />}
  tone="violet"
  onClick={() => openView("responses")}
/>

<StatCard
  title="Critical priority"
  value={stats.critical}
  description="Tickets classified as critical"
  icon={<ShieldCheck size={19} />}
  tone="rose"
  onClick={() => openView("critical")}
/>
            </section>
          )}
          {activeView === "knowledge" && (
  <section className="knowledge-section">

    <div className="knowledge-header">
      <div>
        <h2>Policy Documents</h2>
        <p>Company policies used by ResolveAI's RAG system.</p>
      </div>

      <button
        className="secondary-button"
        onClick={loadKnowledgeBase}
        disabled={knowledgeLoading}
      >
        <RefreshCw
          size={15}
          className={knowledgeLoading ? "spin" : ""}
        />
        Refresh
      </button>
    </div>

    <div className="knowledge-toolbar">
      <div className="search-box knowledge-search">
        <Search size={17} />

        <input
          value={knowledgeSearch}
          onChange={(event) => setKnowledgeSearch(event.target.value)}
          placeholder="Search policy documents..."
        />

        {knowledgeSearch && (
          <button onClick={() => setKnowledgeSearch("")}>
            <X size={15} />
          </button>
        )}
      </div>

      <span className="knowledge-count">
        {filteredKnowledgeDocuments.length} of {knowledgeDocuments.length} documents
      </span>
    </div>

    {knowledgeLoading ? (
      <div className="knowledge-message">
        <RefreshCw size={20} className="spin" />
        Loading policy documents...
      </div>
    ) : knowledgeError ? (
      <div className="knowledge-message knowledge-error">
        {knowledgeError}
        <button className="secondary-button" onClick={loadKnowledgeBase}>
          Retry
        </button>
      </div>
    ) : filteredKnowledgeDocuments.length === 0 ? (
      <div className="knowledge-message">
        No matching policy documents found.
      </div>
    ) : (
      <div className="knowledge-grid">
        {filteredKnowledgeDocuments.map((document) => (
          <button
            key={document.filename}
            className={`knowledge-card ${
              selectedDocument?.filename === document.filename
                ? "selected"
                : ""
            }`}
            onClick={() => setSelectedDocument(document)}
          >
            <div className="knowledge-card-icon">
              <ShieldCheck size={21} />
            </div>

            <h3>{document.title}</h3>

            <span className="knowledge-filename">
              {document.filename}
            </span>

            <span className="knowledge-card-footer">
              {document.content.length.toLocaleString()} characters
              <ArrowUpRight size={16} />
            </span>
          </button>
        ))}
      </div>
    )}

    {selectedDocument && (
      <div className="document-reader">
        <div className="document-reader-header">
          <div>
            <span className="drawer-kicker">POLICY DOCUMENT</span>
            <h2>{selectedDocument.title}</h2>
            <span className="knowledge-filename">
              {selectedDocument.filename}
            </span>
          </div>

          <button
            className="icon-button"
            onClick={() => setSelectedDocument(null)}
            aria-label="Close document"
          >
            <X size={18} />
          </button>
        </div>

        <div className="document-content">
          {selectedDocument.content}
        </div>
      </div>
    )}

  </section>
)}

          {activeView !== "knowledge" && (
  <section className="ticket-section">
            <div className="section-heading">
              <div>
                <h2>
                  {activeView === "review"
                    ? "Escalations waiting for a support decision"
                    : activeView === "responses"
                      ? "Customer tickets with responses generated by ResolveAI"
                      : activeView === "critical"
                        ? "Customer tickets classified as critical priority"
                        : "Customer issues processed by your AI support workflow"}
                </h2>
                <p>
                  {activeView === "review"
                    ? "Escalations waiting for a support decision"
                    : activeView === "responses"
                      ? "Customer tickets with responses generated by ResolveAI"
                      : activeView === "critical"
                        ? "Customer tickets classified as critical priority"
                        : "Customer issues processed by your AI support workflow"}
                </p>
              </div>
              <button
                className="secondary-button"
                onClick={() => {
                  setRefreshing(true);
                  loadTickets();
                }}
              >
                <RefreshCw size={15} /> Refresh
              </button>
            </div>

            <div className="table-toolbar">
              <div className="search-box">
                <Search size={17} />
                <input
                  value={query}
                  onChange={(event) => setQuery(event.target.value)}
                  placeholder="Search tickets, categories or keywords..."
                />
                {query && (
                  <button onClick={() => setQuery("")} aria-label="Clear search">
                    <X size={15} />
                  </button>
                )}
              </div>
              <div className="table-result-count">
                <Filter size={15} /> {filteredTickets.length} results
              </div>
            </div>

            <div className="ticket-table-wrap">
              <table className="ticket-table">
                <thead>
                  <tr>
                    <th>Ticket</th>
                    <th>Customer issue</th>
                    <th>Category</th>
                    <th>Priority</th>
                    <th>Status</th>
                    <th>Created</th>
                  </tr>
                </thead>
                <tbody>
                  {loading ? (
                    <tr>
                      <td colSpan="6" className="table-message">
                        <RefreshCw className="spin" size={20} />
                        Loading tickets...
                      </td>
                    </tr>
                  ) : filteredTickets.length === 0 ? (
                    <tr>
                      <td colSpan="6" className="table-message">
                        <Inbox size={24} />
                        <strong>No tickets found</strong>
                        <span>Submit a new ticket or change your search.</span>
                      </td>
                    </tr>
                  ) : (
                    filteredTickets.map((ticket) => (
                      <tr
                        key={ticket.ticket_id}
                        className={selectedTicketId === ticket.ticket_id ? "selected-row" : ""}
                        onClick={() => {
                          setSelectedTicketId(ticket.ticket_id);
                          setReviewNote("");
                        }}
                      >
                        <td>
                          <span className="ticket-id">
                            #{ticket.ticket_id?.slice(0, 8).toUpperCase()}
                          </span>
                        </td>
                        <td className="issue-cell">
                          <strong>{ticket.classification?.issue_summary || ticket.ticket}</strong>
                          <span>{ticket.ticket}</span>
                        </td>
                        <td>
                          <span className="category-tag">
                            {ticket.classification?.category || "Unclassified"}
                          </span>
                        </td>
                        <td>
                          <span className={`priority-badge ${priorityClass(ticket.classification?.priority)}`}>
                            {ticket.classification?.priority || "—"}
                          </span>
                        </td>
                        <td>
                          <StatusBadge status={ticket.status} />
                        </td>
                        <td className="date-cell">{formatDate(ticket.created_at)}</td>
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
            </div>

            <div className="table-footer">
              <span>Showing {filteredTickets.length} of {tickets.length} tickets</span>
              <span>Live data from MongoDB</span>
            </div>
          </section>)}

          <footer className="page-footer">
            <span>© 2026 ResolveAI</span>
            <span><span className="footer-dot" /> AI support operations</span>
            <span>Powered by LangGraph</span>
          </footer>
        </div>
      </main>

      {selectedTicket && (
        <div className="drawer-backdrop" onClick={() => setSelectedTicketId(null)}>
          <aside className="ticket-drawer" onClick={(event) => event.stopPropagation()}>
            <div className="drawer-header">
              <div>
                <span className="drawer-kicker">TICKET DETAILS</span>
                <h2>#{selectedTicket.ticket_id.slice(0, 8).toUpperCase()}</h2>
              </div>
              <button className="icon-button" onClick={() => setSelectedTicketId(null)}>
                <X size={19} />
              </button>
            </div>

            <div className="drawer-content">
              <div className="drawer-status-row">
                <StatusBadge status={selectedTicket.status} />
                <span className={`priority-badge ${priorityClass(selectedTicket.classification?.priority)}`}>
                  {selectedTicket.classification?.priority || "Unclassified"}
                </span>
              </div>

              <div className="detail-block">
                <label>CUSTOMER COMPLAINT</label>
                <p>{selectedTicket.ticket}</p>
              </div>

              <div className="detail-grid">
                <div className="detail-block">
                  <label>CATEGORY</label>
                  <strong>{selectedTicket.classification?.category || "—"}</strong>
                </div>
                <div className="detail-block">
                  <label>SENTIMENT</label>
                  <strong>{selectedTicket.classification?.sentiment || "—"}</strong>
                </div>
              </div>

              <div className="detail-block">
                <label>AI ISSUE SUMMARY</label>
                <p>{selectedTicket.classification?.issue_summary || "No summary available."}</p>
              </div>

              {selectedTicket.classification?.escalation_reason && (
                <div className="escalation-box">
                  <CircleAlert size={17} />
                  <div>
                    <strong>Escalation reason</strong>
                    <p>{selectedTicket.classification.escalation_reason}</p>
                  </div>
                </div>
              )}

              {selectedTicket.response && (
                <div className="detail-block">
                  <label>AI-GENERATED RESPONSE</label>
                  <p className="response-preview">{selectedTicket.response}</p>
                </div>
              )}

              <div className="detail-block">
                <label>RETRIEVED SOURCES</label>
                <div className="source-list">
                  {selectedTicket.sources?.length
                    ? selectedTicket.sources.map((source) => (
                        <span key={source}><MessageSquareText size={14} /> {source}</span>
                      ))
                    : <span className="muted-text">No sources recorded.</span>}
                </div>
              </div>

              {selectedTicket.status === "awaiting_human_review" && (
                <div className="review-panel">
                  <div className="review-panel-title">
                    <ShieldCheck size={18} />
                    <div>
                      <strong>Human review required</strong>
                      <span>Choose how to handle this escalation.</span>
                    </div>
                  </div>

                  <textarea
                    value={reviewNote}
                    onChange={(event) => setReviewNote(event.target.value)}
                    placeholder="Add an optional review note..."
                    rows={3}
                  />

                  <div className="review-actions">
                    <button
                      className="approve-button"
                      disabled={reviewing}
                      onClick={() => handleReview("accepted")}
                    >
                      <CheckCircle2 size={16} /> Accept escalation
                    </button>
                    <button
                      className="dismiss-button"
                      disabled={reviewing}
                      onClick={() => handleReview("dismissed")}
                    >
                      Dismiss
                    </button>
                  </div>
                  {reviewing && <span className="muted-text">Submitting review...</span>}
                </div>
              )}

              <div className="drawer-meta">
                <span>Created {formatDate(selectedTicket.created_at)}</span>
                <span>Updated {formatDate(selectedTicket.updated_at)}</span>
              </div>
            </div>
          </aside>
        </div>
      )}

      {showNewTicket && (
        <div className="modal-backdrop" onClick={() => !submitting && setShowNewTicket(false)}>
          <section className="new-ticket-modal" onClick={(event) => event.stopPropagation()}>
            <div className="modal-header">
              <div>
                <span className="drawer-kicker">NEW CUSTOMER REQUEST</span>
                <h2>Submit a ticket</h2>
                <p>ResolveAI will classify and process this complaint automatically.</p>
              </div>
              <button
                className="icon-button"
                disabled={submitting}
                onClick={() => setShowNewTicket(false)}
              >
                <X size={19} />
              </button>
            </div>

            <form onSubmit={handleCreateTicket}>
              <label htmlFor="new-ticket">CUSTOMER COMPLAINT</label>
              <textarea
                id="new-ticket"
                value={newTicket}
                onChange={(event) => setNewTicket(event.target.value)}
                placeholder="Describe the customer's issue..."
                rows={6}
                minLength={10}
                maxLength={5000}
                required
              />
              <div className="character-count">{newTicket.length}/5000 characters</div>
              <button
                className="primary-button modal-submit"
                type="submit"
                disabled={submitting || newTicket.trim().length < 10}
              >
                {submitting ? "Processing ticket..." : <><Plus size={17} /> Submit to ResolveAI</>}
              </button>
            </form>
          </section>
        </div>
      )}

      {notice && <div className="toast"><CheckCircle2 size={17} /> {notice}</div>}
    </div>
  );
}

function StatCard({ title, value, description, icon, tone, onClick }) {
  return (
    <button
      type="button"
      className="stat-card"
      onClick={onClick}
      aria-label={`${title}: ${value}. ${description}`}
    >
      <div className={`stat-icon ${tone}`}>
        {icon}
      </div>

      <div className="stat-copy">
        <span>{title}</span>
        <strong>{value}</strong>
        <small>{description}</small>
      </div>

      <ArrowUpRight className="stat-arrow" size={17} />
    </button>
  );
}

function StatusBadge({ status }) {
  let tone = "neutral";

  if (status === "awaiting_human_review") tone = "warning";
  if (status === "response_generated") tone = "success";
  if (status === "escalation_accepted") tone = "violet";
  if (status === "escalation_dismissed") tone = "neutral";
  if (status === "received" || status === "classified") tone = "info";

  return (
    <span className={`status-badge ${tone}`}>
      <span className="status-dot" />
      {statusLabel(status)}
    </span>
  );
}

export default App;
