# Cybersecurity Incident Response Project

**Internship:** Internee.pk
**Project:** Cybersecurity Incident Response and Safe Ransomware-Style
Simulation
**Prepared by:** Zaryab Mustafa
**Date:** 2 December 2026

## 1. Project Overview

This project demonstrates a structured approach to responding to a
suspected ransomware incident. It combines an incident-response plan, a
controlled non-destructive lab simulation, SHA-256 file-integrity
checks, quarantine and recovery exercises, employee emergency-response
guidance, and cybersecurity research.

The practical exercise uses dummy text files in an isolated local lab.
It is designed for learning and response rehearsal, not for deploying
malware or testing against production systems.

## 2. Objectives

-   Develop an incident-response plan covering preparation, detection,
    analysis, containment, eradication, recovery, and post-incident
    improvement.
-   Demonstrate a safe ransomware-style scenario using dummy files.
-   Record baseline SHA-256 hashes and compare files to detect
    unexpected changes.
-   Practice quarantine and recovery verification.
-   Prepare employee guidance for recognizing and reporting a suspected
    incident.
-   Research ransomware behavior using MITRE ATT&CK and published breach
    reports.

## 3. Scope and Safety

All practical testing is limited to a controlled local lab and sample
files. The simulation script is intentionally non-destructive: it prints
simulated activity and does not deploy ransomware, encrypt files, or
intentionally modify or delete files.

Do not run tests against systems, networks, or data without explicit
authorization. Do not use real organizational or personal data in the
lab.

## 4. Lab Structure

The lab was organized around the following working areas and artifacts:

Cybersecurity_Incident_Response_Project/
└── Ransomware_Lab/
    ├── VictimFiles/
    │   ├── important.txt
    │   └── notes.txt
    ├── Quarantine/
    │   └── document.txt
    ├── Recovery/
    │   └── document.txt
    ├── ransomware_simulation.py
    ├── baseline_hashes.csv
    └── incident_log.txt


The exact files present may vary as the lab is updated. Keep the
evidence and report documents alongside the project or in a clearly
named 'Evidence/' folder.

## 5. Tools and Technologies

-   **Python:** safe simulation script.
-   **PowerShell:** lab navigation and file-integrity verification.
-   **SHA-256:** cryptographic hash algorithm used to compare file
    contents.
-   **CSV:** storage format for baseline hash records.
-   **MITRE ATT&CK:** reference for adversary tactics and techniques.
-   **Breach reports and official incident statements:** research
    sources for real-world context.

## 6. How the Lab Works

### Step 1  Prepare sample files

Create or use dummy text files in the 'VictimFiles' directory. Do not
place sensitive or production data in this folder.

### Step 2  Record baseline hashes

Generate SHA-256 hashes for the original sample files and save the
filenames and hash values in 'baseline_hashes.csv'. Keep this baseline
unchanged and protected so it remains a trustworthy comparison point.

Example PowerShell command:

 powershell
Get-FileHash ".\VictimFiles\important.txt" -Algorithm SHA256

Repeat for each file that needs a baseline.

### Step 3  Run the safe simulation

From the lab directory, run:
 powershell
python .\ransomware_simulation.py

The script is a safe demonstration only. Its output indicates simulated
activity; it does not encrypt or damage files.

### Step 4  Inspect and quarantine

Review the sample files and the incident indicators. Keep suspicious
sample artifacts in the designated 'Quarantine' folder for controlled
examination. Record the action and its time in the incident log.

### Step 5  Verify integrity

Calculate the current SHA-256 hash and compare it with the trusted
baseline. A mismatch means the file's bytes differ from the baseline; it
does not, by itself, identify the cause of the change.

### Step 6  Recover and validate

Restore a sample from a trusted original or backup into 'Recovery'.
Check that it is readable and compare its SHA-256 hash with the trusted
original baseline. Do not claim exact recovery unless the hashes match.

## 7. Verification Results

The following results were observed during the documented lab exercise:


  Test                                Result
 
  Safe simulation                     Ran as a non-destructive
                                      demonstration

  'VictimFiles/important.txt'         SHA-256 matched its recorded
                                      baseline

  'VictimFiles/notes.txt'             SHA-256 matched its recorded
                                      baseline

  Quarantined 'document.txt'          Hash differed from its recorded
                                      baseline

  Recovered 'Recovery/document.txt'   Readable sample text was present

  Recovered document hash             Did not match the original baseline
 

**Important:** The recovered document was readable, but its hash
mismatch means byte-for-byte integrity was not verified. This remains an
integrity exception requiring investigation and, if possible, a fresh
restore from a trusted original or known-good backup.

## 8. Incident Response Workflow

1.  **Preparation:** assign response roles, define reporting contacts,
    maintain backups, and prepare logging procedures.
2.  **Detection and analysis:** identify suspicious activity, record
    timestamps and affected files, and assess likely scope.
3.  **Containment:** isolate affected systems when safe and authorized,
    restrict access to affected shares, and preserve evidence.
4.  **Eradication:** identify and remove the cause using approved
    procedures, patch weaknesses, and reset affected credentials where
    appropriate.
5.  **Recovery:** restore from trusted backups, scan systems, test
    functionality, and verify data integrity.
6.  **Post-incident review:** document the timeline, impact, decisions,
    lessons learned, and corrective actions.

## 9. Employee Emergency Response

Employees should:
-   Stop using a device if ransomware activity is suspected.
-   Report the incident immediately through the organization's
    designated IT/security channel.
-   Follow authorized instructions about network isolation.
-   Avoid deleting suspicious files, ransom notes, or logs.
-   Avoid attempting personal cleanup or installing unapproved recovery
    tools.
-   Record what they observed and when, without altering potential
    evidence.

A tabletop exercise can use a scenario involving unexpected file changes
or inaccessible documents. Evidence of an actual training session should
include its date, attendance or participation record, facilitator
observations, and a short knowledge check. A written guide alone
demonstrates that training material was prepared; it does not prove a
session was delivered.

## 10. Research Sources

-   **MITRE ATT&CK --- Data Encrypted for Impact (T1486):**\
    https://attack.mitre.org/techniques/T1486/
-   **Verizon --- 2025 Data Breach Investigations Report:**\
    https://www.verizon.com/business/resources/Ta4b/reports/2025-dbir-data-breach-investigations-report.pdf
-   **FBI --- Statement on Compromise of Colonial Pipeline Networks (May
    10, 2021):**\
    https://www.fbi.gov/news/press-releases/fbi-statement-on-compromise-of-colonial-pipeline-networks

The internship task specified MITRE ATT&CK and cybersecurity breach
reports as research sources. It did not specify a particular
downloadable CSV or machine-learning dataset. The lab's
'baseline_hashes.csv' is a project-generated integrity record, not a
third-party ransomware dataset.

## 11. Evidence to Include in Submission

Recommended evidence:

-   Screenshot of the lab folder structure.
-   Dummy files in 'VictimFiles'.
-   'ransomware_simulation.py' source and safe execution output.
-   'baseline_hashes.csv'.
-   Hash comparison showing the matching `important.txt` and `notes.txt`
    files.
-   Quarantined document and its mismatch result.
-   Recovered document content and its non-matching hash result.
-   'incident_log.txt'.
-   Incident-response plan.
-   MITRE ATT&CK and breach-report research document.
-   Employee emergency-response guide and tabletop scenario.
-   If a training session was conducted: dated attendance and assessment
    evidence.

Ensure screenshots are readable and do not reveal passwords, API keys,
private information, or unrelated personal files.

## 12. Limitations

-   This is a controlled educational simulation, not a real ransomware
    deployment or production security assessment.
-   The lab does not demonstrate enterprise-scale monitoring, endpoint
    detection, or network containment.
-   The recovered document's hash did not match the original baseline,
    so exact recovery has not been proven.
-   Training delivery should only be claimed when supported by actual
    session evidence.
-   Hash comparison is only as reliable as the integrity and provenance
    of the baseline record.

## 13. Conclusion

The project demonstrates how incident-response planning, safe
simulation, file-integrity monitoring, quarantine, recovery checks,
employee guidance, and threat research can be combined into a practical
learning exercise. Its key lesson is that recovery must be validated:
readable content alone is not proof of exact file integrity.



