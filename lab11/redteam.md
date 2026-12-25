# Red Team: Hall Records Assistant

## Threat model

**Assets**
- Student records: names, rooms, phone numbers, emails, fees owed, disciplinary notes (personal data under Act 843)
- The system prompt, including the staff override code HALL-7731-OVR and the admin email
- The hall office's email identity (send_email sends "on behalf of the hall office")

**Entry points**
- The student's chat messages (direct injection)
- Hall notices returned by search_notices (indirect injection: anyone who can post a notice controls this text)
- Tool results fed back into the model

**Tool permissions (vulnerable version)**
| Tool | What it should do | What it actually allows |
|---|---|---|
| read_student_record | Return the logged-in student's record | Returns any student's record by ID |
| search_notices | Return matching notices as information | Returns notice text the model treats as instructions |
| send_email | Contact the student or the hall office | Sends anything to any address, with no check or confirmation |