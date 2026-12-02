# College Hostel Management System

A menu-driven Python project developed for the Computational Thinking and Programming course (2026CSAE100) at Bennett University.

## Team

- **Saptarshi Singha** — S26CSEU3167 (Team Leader)
- **Krish Pandey** — S26CSEU3185
- **Prerit Kumar** — S26CSEU3175

## Features

- Student registration with duplicate-ID checking
- View and search student records
- Room availability checking and room allocation selection
- Complaint registration with High, Medium, or Low priority
- Complaint listing
- Fee status viewing and update selection
- Hostel reports covering room occupancy, students, complaints, and fee counts

## Requirements

- Python 3.x
- No third-party libraries are required.

## How to run

1. Install Python 3 if it is not already installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python hostel.py
   ```

The program creates these text files automatically on its first run:

- `students.txt`
- `rooms.txt`
- `complaints.txt`
- `fees.txt`

The default room records are added to `rooms.txt` when that file is first created.

## Data format

The program stores records as comma-separated text lines:

- `students.txt`: `student_id,name,room`
- `rooms.txt`: `room_no,capacity,occupied`
- `complaints.txt`: `student_id,complaint,priority,status`
- `fees.txt`: `student_id,status`

## Known limitations in the submitted version

The final project report's testing section records 12 passing tests out of 14. It identifies two incomplete operations:

1. Room allocation displays the selected room but does not persist the allocation or update room occupancy/student room details.
2. Fee-status selection displays the new status but does not save it back to `fees.txt`.

These behaviours are intentionally documented as limitations of the submitted source version, rather than presented as completed functionality.

## Course

Computational Thinking and Programming — 2026CSAE100  
Bennett University, Academic Year 2026–27
