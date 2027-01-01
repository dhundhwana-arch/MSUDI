"""100% Synthetic Seed Data for MSU DI Prototype Development & Testing (WS-02 / WS-03).

Contains ZERO real student, faculty, or university records. All identities use
obviously synthetic `.example` addresses and synthetic IDs.
"""

from __future__ import annotations

import sqlite3
from typing import Any

from backend.msudi.core.audit import utc_now_iso
from backend.msudi.core.ids import generate_uuidv7
from backend.msudi.core.security import generate_totp_secret, hash_password

BASE_PERMISSIONS: tuple[tuple[str, str, str], ...] = (
    ("iam:users:read", "MOD-01", "List and inspect user accounts"),
    ("iam:users:write", "MOD-01", "Provision new user accounts"),
    ("iam:users:admin", "MOD-01", "Suspend, unlock, or deactivate user accounts"),
    ("iam:roles:read", "MOD-01", "List roles and permissions"),
    ("iam:roles:write", "MOD-01", "Create roles and manage role assignments"),
    ("iam:delegations:write", "MOD-01", "Create time-bound delegated access grants"),
    ("iam:service_accounts:admin", "MOD-01", "Register and manage service accounts"),
    ("iam:keys:admin", "MOD-01", "Rotate JWT signing keys"),
    ("audit:events:read", "MOD-19", "Read and verify Tier 1 audit log chain"),
    ("finance:ledger:write", "MOD-05", "Post financial ledger entries"),
    ("welfare:scholarship:approve", "MOD-09", "Sanction scholarship awards"),
    ("exam:grades:enter", "MOD-04", "Enter student examination marks"),
    ("exam:grades:approve", "MOD-04", "Approve and publish examination results"),
    ("org:departments:write", "MOD-08", "Manage academic faculties, departments, timetables, and workload"),
    ("org:departments:read", "MOD-08", "Read organizational hierarchy and workload allocations"),
    ("admissions:manage", "MOD-02", "Manage admission cycles, verification, and merit allotments"),
    ("academics:manage", "MOD-03", "Manage programs, courses, student profiles, and enrollments"),
    ("attendance:mark", "MOD-06", "Create sessions, mark/correct attendance, and generate eligibility snapshots"),
    ("exam:manage", "MOD-04", "Create exam sessions and register eligible students"),
    ("finance:manage", "MOD-05", "Define fee structures, invoices, ledger entries, and receipts"),
    ("faculty:workspace:write", "MOD-07", "Manage faculty profile and academic activities"),
    ("faculty:workspace:read", "MOD-07", "Read own faculty workspace and assigned academic activities"),
    ("welfare:manage", "MOD-09", "Manage scholarship schemes, awards, and welfare grievances"),
    ("campus:manage", "MOD-10", "Manage hostels, rooms, and student allotments"),
    ("library:manage", "MOD-11", "Manage library catalog and circulation"),
    ("helpdesk:manage", "MOD-12", "Manage and resolve student help desk tickets"),
    ("notifications:dispatch", "MOD-13", "Run local notification worker and dispatch announcements"),
    ("events:manage", "MOD-14", "Manage campus events and campus opportunities"),
    ("research:manage", "MOD-15", "Manage research projects and ethics approvals"),
    ("placements:manage", "MOD-16", "Manage alumni directory and placement opportunities"),
    ("placements:apply", "MOD-16", "Submit placement applications for open opportunities"),
    ("governance:read", "MOD-17", "Read institutional governance bodies, policies, decisions, and history"),
    ("governance:manage", "MOD-17", "Create governance bodies, draft policies, and propose institutional decisions"),
    ("governance:approve", "MOD-17", "Approve and publish governance policies and institutional decisions"),
    ("analytics:read", "MOD-18", "Read aggregated institutional and department analytics and reports"),
    ("analytics:reports:generate", "MOD-18", "Generate and persist aggregated institutional analytics reports"),
    ("security:audit:write", "MOD-19", "Record classified security audit events and manage retention policies"),
    ("security:privacy:manage", "MOD-19", "Review and resolve privacy/DPDP requests"),
    ("integration:read", "MOD-20", "Read integration connectors, API versions, health, outbox, and safe logs"),
    ("integration:manage", "MOD-20", "Register/manage mock connectors, API versions, and synthetic adapter calls"),
    ("ai:query:execute", "SUB-AI-01", "Submit read-only permission-scoped RAG queries to the university assistant"),
    ("ai:helpdesk:assist", "SUB-AI-01", "Request advisory help desk ticket classification (human-in-the-loop)"),
    ("ai:discovery:read", "SUB-AI-01", "Search public and published university discovery knowledge feeds"),
    ("ai:sources:read", "SUB-AI-01", "List authorized indexed AI knowledge collections and document references"),
    ("ai:index:admin", "SUB-AI-01", "Ingest synthetic documents and trigger read-only incremental index sync"),
    ("ai:health:read", "SUB-AI-01", "Inspect SUB-AI-01 readiness, provider mode, and safety status"),
)

BASE_ROLES: tuple[tuple[str, str, str, int, tuple[str, ...]], ...] = (
    (
        "SYS_ADMIN",
        "System & Security Administrator",
        "Full IAM and audit governance role (MFA required)",
        1,
        (
            "iam:users:read",
            "iam:users:write",
            "iam:users:admin",
            "iam:roles:read",
            "iam:roles:write",
            "iam:delegations:write",
            "iam:service_accounts:admin",
            "iam:keys:admin",
            "audit:events:read",
            "org:departments:write",
            "org:departments:read",
            "admissions:manage",
            "academics:manage",
            "attendance:mark",
            "exam:manage",
            "exam:grades:approve",
            "finance:manage",
            "finance:ledger:write",
            "faculty:workspace:write",
            "faculty:workspace:read",
            "welfare:manage",
            "welfare:scholarship:approve",
            "campus:manage",
            "library:manage",
            "helpdesk:manage",
            "notifications:dispatch",
            "events:manage",
            "research:manage",
            "placements:manage",
            "governance:read",
            "governance:manage",
            "governance:approve",
            "analytics:read",
            "analytics:reports:generate",
            "security:audit:write",
            "security:privacy:manage",
            "integration:read",
            "integration:manage",
            "ai:query:execute",
            "ai:helpdesk:assist",
            "ai:discovery:read",
            "ai:sources:read",
            "ai:index:admin",
            "ai:health:read",
        ),
    ),
    (
        "STUDENT",
        "Student",
        "Standard authenticated student self-service role",
        0,
        ("placements:apply", "ai:query:execute", "ai:discovery:read", "ai:sources:read", "ai:health:read"),
    ),
    (
        "FACULTY",
        "Faculty Member",
        "Teaching faculty role with grade entry capability",
        0,
        ("exam:grades:enter", "attendance:mark", "org:departments:read", "faculty:workspace:write", "faculty:workspace:read", "ai:query:execute", "ai:helpdesk:assist", "ai:discovery:read", "ai:sources:read", "ai:health:read"),
    ),
    (
        "EXAM_CONTROLLER",
        "Controller of Examinations",
        "Privileged exam result approval role (MFA required; SoD with FACULTY grade entry)",
        1,
        ("exam:grades:approve", "audit:events:read"),
    ),
    (
        "FINANCE_OFFICER",
        "Finance Officer",
        "Privileged fee ledger posting role (MFA required; SoD with WELFARE_OFFICER)",
        1,
        ("finance:ledger:write",),
    ),
    (
        "WELFARE_OFFICER",
        "Scholarship & Welfare Officer",
        "Scholarship sanction role (SoD with FINANCE_OFFICER)",
        1,
        ("welfare:scholarship:approve",),
    ),
)

SOD_RULES: tuple[tuple[str, str, str], ...] = (
    ("FINANCE_OFFICER", "WELFARE_OFFICER", "COR-06 SoD: Scholarship sanctioner cannot directly post finance disbursements"),
    ("FACULTY", "EXAM_CONTROLLER", "FR-EXAM-002 SoD: Marks entry role cannot self-approve exam result publication"),
)


def seed_synthetic_iam(conn: sqlite3.Connection) -> dict[str, Any]:
    """Idempotently seed baseline RBAC roles, permissions, SoD rules, and synthetic test users."""
    now = utc_now_iso()
    perm_ids: dict[str, str] = {}

    for code, mod_id, desc in BASE_PERMISSIONS:
        row = conn.execute("SELECT id FROM iam__permissions WHERE code = ?", (code,)).fetchone()
        if row:
            perm_ids[code] = row["id"]
        else:
            pid = generate_uuidv7()
            conn.execute(
                "INSERT INTO iam__permissions (id, code, module_id, description) VALUES (?, ?, ?, ?)",
                (pid, code, mod_id, desc),
            )
            perm_ids[code] = pid

    role_ids: dict[str, str] = {}
    for code, name, desc, req_mfa, perms in BASE_ROLES:
        row = conn.execute("SELECT id FROM iam__roles WHERE code = ?", (code,)).fetchone()
        if row:
            rid = row["id"]
        else:
            rid = generate_uuidv7()
            conn.execute(
                "INSERT INTO iam__roles (id, code, name, description, requires_mfa, is_system, created_at) VALUES (?, ?, ?, ?, ?, 1, ?)",
                (rid, code, name, desc, req_mfa, now),
            )
        role_ids[code] = rid
        for pcode in perms:
            conn.execute(
                "INSERT OR IGNORE INTO iam__role_permissions (role_id, permission_id) VALUES (?, ?)",
                (rid, perm_ids[pcode]),
            )

    for ra, rb, reason in SOD_RULES:
        conn.execute(
            "INSERT OR IGNORE INTO iam__sod_policy_rules (id, role_code_a, role_code_b, reason) VALUES (?, ?, ?, ?)",
            (generate_uuidv7(), ra, rb, reason),
        )

    # Synthetic Academic Faculty & Department UUIDv7 IDs (MSU Baroda naming disambiguation)
    synth_acad_faculty_id = generate_uuidv7()
    synth_dept_id = generate_uuidv7()

    # Synthetic Admin (MFA enabled)
    admin_mfa_secret = generate_totp_secret()
    admin_row = conn.execute("SELECT id, mfa_secret FROM iam__users WHERE username = 'synth_admin'").fetchone()
    if admin_row:
        admin_id = admin_row["id"]
        admin_mfa_secret = admin_row["mfa_secret"]
    else:
        admin_id = generate_uuidv7()
        conn.execute(
            """
            INSERT INTO iam__users (
                id, username, email, full_name, user_type, employee_code,
                academic_faculty_id, department_id, password_hash, status,
                mfa_enabled, mfa_secret, created_at, updated_at
            ) VALUES (?, 'synth_admin', 'synth.admin@msudi.example', 'Synthetic Admin', 'STAFF',
                      'SYN-EMP-0001', ?, ?, ?, 'ACTIVE', 1, ?, ?, ?)
            """,
            (admin_id, synth_acad_faculty_id, synth_dept_id, hash_password("SynthAdmin#2027!"), admin_mfa_secret, now, now),
        )
        conn.execute(
            "INSERT INTO iam__user_role_assignments (id, user_id, role_id, assigned_by, assigned_at) VALUES (?, ?, ?, ?, ?)",
            (generate_uuidv7(), admin_id, role_ids["SYS_ADMIN"], admin_id, now),
        )

    # Synthetic Student (non-MFA standard user)
    student_row = conn.execute("SELECT id FROM iam__users WHERE username = 'synth_student_01'").fetchone()
    if student_row:
        student_id = student_row["id"]
    else:
        student_id = generate_uuidv7()
        conn.execute(
            """
            INSERT INTO iam__users (
                id, username, email, full_name, user_type, prn,
                academic_faculty_id, department_id, password_hash, status,
                mfa_enabled, created_at, updated_at
            ) VALUES (?, 'synth_student_01', 'synth.student01@msudi.example', 'Synthetic Student One', 'STUDENT',
                      'SYNPRN20270001', ?, ?, ?, 'ACTIVE', 0, ?, ?)
            """,
            (student_id, synth_acad_faculty_id, synth_dept_id, hash_password("SynthStudent#2027!"), now, now),
        )
        conn.execute(
            "INSERT INTO iam__user_role_assignments (id, user_id, role_id, scope_academic_faculty_id, scope_department_id, assigned_by, assigned_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (generate_uuidv7(), student_id, role_ids["STUDENT"], synth_acad_faculty_id, synth_dept_id, admin_id, now),
        )

    conn.commit()
    return {
        "admin_id": admin_id,
        "admin_username": "synth_admin",
        "admin_password": "SynthAdmin#2027!",
        "admin_mfa_secret": admin_mfa_secret,
        "student_id": student_id,
        "student_username": "synth_student_01",
        "student_password": "SynthStudent#2027!",
        "academic_faculty_id": synth_acad_faculty_id,
        "department_id": synth_dept_id,
        "role_ids": role_ids,
    }
