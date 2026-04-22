# Database Snapshot

## Table: hospitals

| hospital_id | name | location | contact | email | hashed_password | role |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Central Command Clinic | Sector 4, Core City | 555-1001 | central@odms.com | $2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2 | hospital |
| 2 | Apex Medical Node | Sector 9, Edge City | 555-2002 | apex@odms.com | $2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2 | hospital |
| 3 | mgm | chennai | 044588 | mgm@obms.com | $2b$12$QcjdYGjrqOwr/cL1Yj1xZ.GowMRS2ojbgapUPrwLSVAJ3WfXWf1AK | hospital |
| 4 | MGM | chennai  | 8248546844 | MGM@mail.com | $2b$12$iVRMsYfvIPoj0Gf0fOR7Ouc99aCHjZftxz2VhENqSz4Kt3aFBqaV2 | hospital |
| 5 | SIMS | ramapuram  | 7894125563 | SIMS@gmail.com | $2b$12$Rg/h9/PTeZUJ/DFFb8JO2.CuWgcELijDMRM/ZHcNV5TF1zUlZgumC | hospital |
| 6 | MGM | Arumbakkam  | 0440444 | mgm@gmail.com | $2b$12$2P01Kx14FObAMx/yUnvR.Ow.rvXGBX.IwYUUUPAzPcYJmE3CmIugm | hospital |

## Table: admins

| admin_id | name | email | hashed_password | role | created_at |
| --- | --- | --- | --- | --- | --- |

## Table: donors

| donor_id | name | age | blood_group | organs_to_donate | medical_history | status | hospital_id | email | hashed_password | role | contact | address | past_surgeries | medications | vitals |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | John Shepard | 32 | O+ | Kidney | Healthy standard vitals | Registered | 1 | john@test.com | $2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2 | donor |  |  |  |  |  |
| 2 | Sarah Kerrigan | 28 | A- | Heart | High athletic stamina | Registered | 2 | sarah@test.com | $2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2 | donor |  |  |  |  |  |
| 3 | Marcus Fenix | 45 | B+ | Lungs | Smoker, 5 years clear | Registered | 1 | marcus@test.com | $2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2 | donor |  |  |  |  |  |
| 4 | Aloy Nora | 22 | AB+ | Liver | No known issues | Registered | 2 | aloy@test.com | $2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2 | donor |  |  |  |  |  |
| 5 | Master Chief | 41 | O- | Kidney | Super-soldier physiology | Registered | 1 | chief@test.com | $2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2 | donor |  |  |  |  |  |
| 6 | raja  | 28 | A+ | heart  |  | Pending |  | raja@gmail.com | $2b$12$B3oME3ckaJFZGv.2O7GHKeQlnZsXRZgJ3Ijl24cs/2zSy9nCoOidW | donor |  |  |  |  |  |
| 7 | jagadeep  | 38 | O+ | Kidney,Liver,BoneMarrow,Blood,Heart,Lungs,Liver,Kidneys,Corneas,Pancreas | none | Pending |  | jaga@123 | $2b$12$Qt/KIXNCEzjPsgO5zKsPae4WO7A2DXlPkwgqnnv17BlllCW19URdy | donor | 9248546840 | mmda colony , arumbakkam | none | none |  |
| 8 | jagadeep  | 29 | A+ | Pledge pending | none | Pending |  | jagadeep@123 | $2b$12$2jmmBFvoavzoREFneEQob.3W1vgk5MHRJWrtJ7YxbdtaK3OG4i0rG | donor |  |  |  |  |  |
| 9 | ram | 30 | B+ | Pledge pending | non | Pending |  | ram@123 | $2b$12$R423N5TJzrbZf2FJD0qLiuk52VCe5Suy1RFrqad6x459neA0xpIT2 | donor |  |  |  |  |  |

## Table: recipients

| recipient_id | name | age | blood_group | required_organ | urgency_level | emergency_flag | hospital_id |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Isaac Clarke | 39 | O+ | Kidney | 8 | 1 | 1 |
| 2 | Gordon Freeman | 40 | A- | Heart | 10 | 1 | 2 |
| 3 | Lara Croft | 31 | B+ | Lungs | 5 | 0 | 1 |
| 4 | Nathan Drake | 38 | AB+ | Liver | 7 | 0 | 2 |
| 5 | Arthur Morgan | 36 | A+ | Kidney | 9 | 1 | 1 |
| 6 | Commander Shepard | 33 | O- | Kidney | 10 | 1 | 2 |

## Table: organs

| organ_id | donor_id | organ_type | availability_status | expiry_time |
| --- | --- | --- | --- | --- |
| 1 | 1 | Kidney | Available | 2026-04-07 14:02:38.938362 |
| 2 | 2 | Heart | Reserved | 2026-04-07 14:02:38.938362 |
| 3 | 3 | Lungs | Available | 2026-04-07 14:02:38.938362 |
| 4 | 4 | Liver | Available | 2026-04-07 14:02:38.938362 |
| 5 | 5 | Kidney | Available | 2026-04-07 14:02:38.938362 |
| 6 | 6 | heart  | Available | 2026-04-06 18:18:42.079163 |
| 7 | 7 | Pledge pending | Available | 2026-04-10 14:54:56.716230 |
| 8 | 8 | Pledge pending | Available | 2026-04-10 15:18:26.626551 |
| 9 | 9 | Pledge pending | Available | 2026-04-10 15:19:34.238065 |

## Table: transplants

| transplant_id | donor_id | recipient_id | organ_id | hospital_id | transplant_date | status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 2 | 2 | 2 | 2026-04-05 14:18:45 | Scheduled |

