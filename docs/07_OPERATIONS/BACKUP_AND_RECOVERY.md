# Backup and Recovery Strategy — MSU DI

> **Status:** Operational Design Specification (`Planned` for Phase 12). Recovery objectives below are engineering design targets, not yet verified on a live deployment.

## 1. Target Recovery Objectives (Planned)

- **Recovery Point Objective (RPO):** `<= 15 minutes` for core transactional PostgreSQL data via continuous Write-Ahead Log (WAL) archiving.
- **Recovery Time Objective (RTO):** `<= 4 hours` for full core database and API service restoration in a clean infrastructure environment.

## 2. 3-2-1 Backup Architecture

1. **3 Copies of Data:** Primary PostgreSQL database + local/regional snapshot + geographically separated encrypted off-site archive.
2. **2 Different Storage Media:** Active database block storage + immutable S3-compatible object storage (Object Lock / WORM enabled for ransomware protection).
3. **1 Off-Site / Air-Gapped Copy:** Separate account/credential boundary so compromised production credentials cannot delete backups.

## 3. Backup Schedule & Encryption (Planned)

- **Continuous:** PostgreSQL WAL segment archiving every 5–15 minutes.
- **Daily:** Automated full encrypted database backup (`pg_basebackup` / `pg_dump`) retained for 30 days.
- **Monthly:** Verified archival snapshot retained per statutory/institutional retention schedule.
- **Encryption:** All backup archives encrypted with AES-256-GCM prior to upload; decryption keys stored in a separate KMS/secret boundary.

## 4. Mandatory Restore Drills

Untested backups are not backups. Once deployed in Staging (Phase 12) and any future institutional pilot:

- Automated monthly restore verification into an isolated sandbox database.
- Integrity check verifying row counts, foreign-key consistency, and audit-log hash chain continuity.
- Documented drill report recording actual measured restore time against the 4-hour RTO target.
