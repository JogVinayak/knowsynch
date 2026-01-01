# KnowSynch - Multi-Persona Learning Management System
## User Stories & Journey Maps

---

## Table of Contents
1. [Student Persona](#student-persona)
2. [Teacher Persona](#teacher-persona)
3. [Parent/Guide Persona](#parentguide-persona)
4. [Admin Persona](#admin-persona)
5. [Office Staff Persona](#office-staff-persona) ⭐ NEW
6. [Content Admin Persona](#content-admin-persona) ⭐ NEW
7. [Cross-Persona Interactions](#cross-persona-interactions)
8. [Notification Triggers](#notification-triggers)
9. [Reporting Requirements](#reporting-requirements)
10. [Git-Like Content Management](#git-like-content-management) ⭐ NEW

---

## Student Persona

### Profile
**Name**: Arjun (15 years old, 10th Grade)
- Enrolled in 6 subjects: Mathematics, Physics, Chemistry, Biology, English, History
- Has different teachers for each subject
- Learning style: Visual learner, benefits from spaced repetition
- Goals: Improve test scores, maintain consistent study habits

### Daily Workflow

#### Morning (7:00 AM - 8:00 AM)
1. **Login to KnowSynch**
   - Dashboard shows today's tasks:
     - 3 flashcard reviews due (Math, Physics, Chemistry)
     - 1 new note unlocked by teacher (Biology - Cell Division)
     - 2 missed tasks from yesterday (highlighted in red)

2. **Notification Review**
   - Push notification: "Mrs. Sharma unlocked a new Biology note: Cell Division"
   - Email notification sent to parent simultaneously

#### After School (4:00 PM - 6:00 PM)
3. **Study Session Begins**
   - Opens new Biology note "Cell Division"
   - Reads markdown content with diagrams
   - Uses highlight tool to mark important concepts:
     - Highlights "Mitosis has 4 phases" in yellow
     - Highlights "PMAT - Prophase, Metaphase, Anaphase, Telophase" in green
   - All highlights are private (only visible to Arjun)

4. **Active Recall - Flashcards**
   - Navigates to "My Tasks" section
   - Starts Math flashcard review (15 cards due)
   - For each flashcard:
     - Question appears
     - Arjun tries to recall answer
     - Reveals answer
     - Rates difficulty (1-5):
       - 1 = Very Hard → Review tomorrow
       - 2 = Hard → Review in 3 days
       - 3 = Medium → Review in 7 days
       - 4 = Easy → Review in 14 days
       - 5 = Very Easy → Review in 30 days
   - System automatically schedules next review based on rating
   - Marks task as "Completed" when finished

5. **Practice Test**
   - Teacher assigned a Physics quiz (10 questions)
   - Marks task as "Started"
   - Completes quiz, submits answers
   - Gets instant score: 8/10 (80%)
   - System marks task as "Completed"
   - Score stored for weekly report

#### Evening (8:00 PM)
6. **Missed Task Alert**
   - Arjun didn't complete Chemistry flashcards by 7:00 PM deadline
   - System automatically:
     - Moves task to "Missed Tasks" list
     - Sends immediate notification to parent (WhatsApp/Email)
     - Parent receives: "Arjun missed Chemistry flashcard review scheduled for 7:00 PM"

### Weekly Cycle

#### Sunday (8:00 PM)
7. **Weekly Performance Report**
   - Email arrives with subject: "Your Weekly Learning Report - Week of Dec 23-29"
   - Report contains:
     - **Tasks Completed**: 42/50 (84%)
     - **Tasks Missed**: 8 (16%)
     - **Average Test Score**: 78% (↑ 5% from last week)
     - **Current Streak**: 12 days
     - **Subject Breakdown**:
       - Math: 15 tasks, 2 missed, avg score 82%
       - Physics: 10 tasks, 1 missed, avg score 75%
       - Chemistry: 8 tasks, 3 missed, avg score 70% ⚠️
       - Biology: 7 tasks, 0 missed, avg score 90% ✓
       - English: 6 tasks, 1 missed, avg score 76%
       - History: 6 tasks, 1 missed, avg score 80%
     - **Revision Adherence**: 88% (followed spaced repetition schedule)
     - **Time Spent Studying**: 14 hours 32 minutes

### User Journey Map

```
Login → Dashboard → View Tasks → Study New Notes → Highlight Important Concepts
  ↓
Complete Flashcard Reviews → Rate Difficulty → System Schedules Next Review
  ↓
Take Practice Tests → Submit Answers → View Score
  ↓
End of Day → System Checks Missed Tasks → Notifies Parent if Any
  ↓
Sunday Evening → Receive Weekly Performance Report
```

### Feature Requirements

#### Must Have
- [ ] View all subjects enrolled in
- [ ] Access notes unlocked by teachers for each subject
- [ ] Highlight tool for marking important text in notes
- [ ] Task list showing pending/started/completed/missed tasks
- [ ] Flashcard review interface with ease rating (1-5)
- [ ] Test-taking interface with instant scoring
- [ ] Notification center showing all alerts
- [ ] Weekly performance dashboard
- [ ] Mobile-responsive design

#### Nice to Have
- [ ] Dark mode for late-night studying
- [ ] Progress charts/graphs by subject
- [ ] Study timer with Pomodoro technique
- [ ] Bookmark feature for notes
- [ ] Search across all notes

### Pain Points Addressed
- **Forgetting to revise**: Spaced repetition system sends reminders
- **Lack of accountability**: Parent gets notified of missed tasks
- **Unclear progress**: Weekly reports show performance trends
- **Inconsistent study habits**: Task system creates routine

---

## Teacher Persona

### Profile
**Name**: Mrs. Sharma (35 years old, Biology Teacher)
- Teaches Biology to 120 students across 4 sections (10th Grade)
- Also teaches Environmental Science to 60 students (9th Grade)
- Years of experience: 12 years
- Goals: Ensure all students understand concepts, track weak students

### Daily Workflow

#### Morning Preparation (7:30 AM - 8:30 AM)
1. **Login to Teacher Dashboard**
   - Overview shows:
     - 180 students across 2 subjects
     - 15 notes published this week
     - Average class performance: 76%
     - 12 students below 60% (needs attention)

2. **Create New Note**
   - Clicks "Create Note" for Biology
   - Selects topic: "Cell Division"
   - Uses markdown editor:
     ```markdown
     # Cell Division

     ## Introduction
     Cell division is the process by which cells reproduce...

     ## Types of Cell Division
     1. **Mitosis** - Produces identical cells
     2. **Meiosis** - Produces sex cells

     ## Mitosis Phases (PMAT)
     - **P**rophase: Chromatin condenses into chromosomes
     - **M**etaphase: Chromosomes align at cell equator
     - **A**naphase: Sister chromatids separate
     - **T**elophase: Nuclear membrane reforms

     ![Mitosis Diagram](uploaded_image_url)
     ```
   - Saves as draft

3. **Publish and Unlock Note**
   - Reviews note for accuracy
   - Clicks "Publish"
   - Selects which students/sections to unlock for:
     - ✓ Section A (30 students)
     - ✓ Section B (30 students)
     - ✓ Section C (30 students)
     - ✓ Section D (30 students)
   - Clicks "Unlock for Selected Students"
   - System automatically:
     - Sends notification to all 120 students: "New Biology note unlocked: Cell Division"
     - Sends email to all 120 parents: "Mrs. Sharma unlocked a new Biology topic for your child"

#### After Teaching (3:00 PM - 4:00 PM)
4. **Create Practice Test**
   - Navigates to "Tests" section
   - Creates new test: "Cell Division Quiz"
   - Adds 10 multiple-choice questions
   - Sets deadline: Tomorrow 6:00 PM
   - Assigns to all 120 Biology students
   - System creates task for each student

5. **Check Student Progress**
   - Clicks "My Students" → Filters by Biology
   - Views table:
     | Student Name | Tasks Completed | Tasks Missed | Avg Score | Status |
     |--------------|----------------|--------------|-----------|---------|
     | Arjun Kumar  | 42/50 (84%)    | 8            | 78%       | 🟢 Good |
     | Priya Patel  | 35/50 (70%)    | 15           | 62%       | 🟡 Needs Help |
     | Ravi Singh   | 28/50 (56%)    | 22           | 48%       | 🔴 At Risk |
   - Clicks on "Ravi Singh" to view detailed report:
     - Missed 5 flashcard reviews this week
     - Failed last 2 tests (40%, 35%)
     - Parent hasn't been checking weekly reports
   - Sends personalized message to Ravi's parent

### Weekly Cycle

#### Sunday (8:00 PM)
6. **Weekly Teacher Report**
   - Email arrives: "Your Weekly Teaching Report - Week of Dec 23-29"
   - Report contains:
     - **Students Overview**:
       - Total students: 180
       - Active students: 165 (91%)
       - Inactive students: 15 (9%)
     - **Performance by Subject**:
       - Biology (120 students):
         - Average score: 76%
         - Tasks completed: 88%
         - Students below 60%: 8
       - Environmental Science (60 students):
         - Average score: 82%
         - Tasks completed: 91%
         - Students below 60%: 2
     - **Engagement Metrics**:
       - Notes published: 15
       - Tests created: 6
       - Student questions answered: 24
     - **At-Risk Students**: 10 students need intervention
     - **Top Performers**: 25 students scoring above 90%

### User Journey Map

```
Login → Dashboard Overview → Create New Note (Markdown Editor)
  ↓
Publish Note → Select Students → Unlock Note → Students & Parents Notified
  ↓
Create Practice Test → Set Deadline → Assign to Students
  ↓
Monitor Student Progress → Identify Weak Students → Contact Parents
  ↓
Sunday Evening → Receive Weekly Teaching Report → Plan Next Week
```

### Feature Requirements

#### Must Have
- [ ] Markdown editor for creating notes with image upload
- [ ] Publish/draft note system
- [ ] Selective unlock (by student, section, or all)
- [ ] Student list with performance metrics
- [ ] Create tests/quizzes with MCQ support
- [ ] View individual student detailed reports
- [ ] Bulk actions (assign tasks to multiple students)
- [ ] Weekly performance analytics

#### Nice to Have
- [ ] Templates for common note structures
- [ ] Copy note from previous year
- [ ] Auto-grade short answer questions (AI)
- [ ] Student engagement heatmap
- [ ] Export student data to CSV

### Interaction Flows

#### Flow 1: Publishing a New Note
```
Teacher Dashboard → Subjects → Select Biology → Create Note
  ↓
Write Content in Markdown → Upload Images/Diagrams → Preview
  ↓
Save as Draft OR Publish → If Published: Select Students/Sections
  ↓
Click "Unlock" → Confirmation Modal → Unlock
  ↓
System Actions:
  - Send notification to all selected students
  - Send email to all parents of selected students
  - Create "New Note Available" task for students
  - Log activity in teacher's weekly report
```

#### Flow 2: Monitoring Struggling Student
```
Teacher Dashboard → My Students → Sort by "Avg Score" (ascending)
  ↓
Identify student with <60% score → Click student name
  ↓
View Detailed Report:
  - Task completion rate by subject
  - Test scores over time (line chart)
  - Missed tasks list
  - Time spent studying
  - Last active timestamp
  ↓
Actions Available:
  - Send message to student
  - Send alert to parent
  - Schedule one-on-one session
  - Assign remedial tasks
```

---

## Parent/Guide Persona

### Profile
**Name**: Mr. Kumar (42 years old, Parent)
- Father of Arjun (10th grade student)
- Works full-time, limited time to monitor studies
- Goals: Ensure child stays on track, early intervention if falling behind

### Daily Workflow

#### Morning (8:00 AM)
1. **Check Notifications**
   - WhatsApp notification: "Arjun's teacher unlocked a new Biology note: Cell Division"
   - Email notification with same info
   - No action needed, just awareness

#### Evening (8:30 PM)
2. **Missed Task Alert**
   - Urgent notification: "⚠️ Arjun missed Chemistry flashcard review (due 7:00 PM)"
   - Opens KnowSynch parent app
   - Sees missed task details:
     - Subject: Chemistry
     - Task: Flashcard Review (15 cards)
     - Original deadline: 7:00 PM
     - Status: Missed
   - Talks to Arjun about time management

#### Quick Check (Any time)
3. **Login to Parent Dashboard**
   - Overview shows:
     - Today's Tasks: 5 completed, 1 missed
     - This Week: 42/50 tasks completed (84%)
     - Recent Scores: Math Test (82%), Physics Quiz (75%)
     - Current Streak: 12 days 📈
     - Subjects Needing Attention: Chemistry (3 missed tasks this week) 🔴

### Weekly Cycle

#### Sunday (8:00 PM)
4. **Weekly KPI Report**
   - Email arrives: "Arjun's Weekly Learning Report - Week of Dec 23-29"
   - Report contains:
     - **Performance Summary**:
       - Tasks completed: 42/50 (84%) ↓ 4% from last week
       - Average test score: 78% ↑ 5% from last week
       - Study time: 14h 32m (target: 15h)
     - **Subject-wise Breakdown**:
       - 🟢 Biology: 90% (excellent, no missed tasks)
       - 🟢 Math: 82% (good, 2 missed tasks)
       - 🟡 Chemistry: 70% (needs attention, 3 missed tasks) ⚠️
       - 🟡 Physics: 75% (average, 1 missed task)
     - **Behavioral Patterns**:
       - Most productive time: 4:00 PM - 6:00 PM
       - Missed tasks usually in: Chemistry (40%), Math (25%)
       - Revision adherence: 88%
     - **Actionable Insights**:
       - ⚠️ Chemistry performance declining, consider tutor
       - ✓ Biology improvement significant, keep up momentum
       - 💡 Recommend discussing time management for evening tasks

5. **Parent Actions**
   - Reviews report with Arjun
   - Discusses Chemistry challenges
   - Decides to:
     - Schedule extra Chemistry study time
     - Contact Mrs. Sharma for remedial resources
     - Set phone reminder for 6:30 PM (before task deadlines)

### User Journey Map

```
Receive Notification (New Note/Missed Task) → Check Parent Dashboard
  ↓
View Today's Activity → Check Task Completion Status
  ↓
If Missed Task → Talk to Child → Take Corrective Action
  ↓
Sunday Evening → Receive Weekly Report → Review Performance Trends
  ↓
Identify Problem Areas → Discuss with Child → Contact Teachers if Needed
```

### Feature Requirements

#### Must Have
- [ ] Real-time notifications for missed tasks
- [ ] Daily activity summary dashboard
- [ ] Weekly KPI email reports
- [ ] Subject-wise performance breakdown
- [ ] Historical performance charts
- [ ] Direct messaging with teachers
- [ ] Mobile app for on-the-go monitoring

#### Nice to Have
- [ ] Set custom alerts (e.g., if score drops below X%)
- [ ] Compare child's performance with class average (anonymized)
- [ ] Export reports as PDF
- [ ] Multi-child support (if multiple kids)
- [ ] Suggestions for tutors/resources

### Notification Triggers for Parents

| Event | Timing | Channel | Example |
|-------|--------|---------|---------|
| Note Unlocked | Immediate | Email + App | "Mrs. Sharma unlocked Biology note: Cell Division" |
| Task Missed | Immediate (when deadline passes) | Email + WhatsApp + App | "⚠️ Arjun missed Chemistry flashcard review (due 7:00 PM)" |
| Low Test Score | Within 5 min of test completion | Email + App | "Arjun scored 45% on Physics quiz (below 60% threshold)" |
| 3+ Consecutive Missed Tasks | Immediate after 3rd miss | Email + WhatsApp | "🚨 Arjun has missed 3 tasks in a row, immediate attention needed" |
| Weekly Report | Sunday 8:00 PM | Email | "Arjun's Weekly Learning Report - Week of Dec 23-29" |
| Streak Milestone | When achieved | App | "🎉 Arjun completed 30-day study streak!" |

---

## Admin Persona

### Profile
**Name**: Dr. Verma (50 years old, School Principal)
- Oversees 50 teachers across all subjects
- Manages 1200 students (grades 6-12)
- Goals: Ensure high teacher engagement, monitor system-wide performance

### Daily Workflow

#### Morning Review (8:00 AM - 9:00 AM)
1. **Login to Admin Dashboard**
   - System overview:
     - **Active Users**:
       - Students: 1180/1200 (98%)
       - Teachers: 48/50 (96%)
       - Parents: 1050/1200 (87%)
     - **Today's Activity**:
       - Notes published: 23
       - Tasks created: 450
       - Tests taken: 320
       - Average system uptime: 99.8%

2. **Monitor Teacher Activity**
   - Clicks "Teachers" tab
   - Views table:
     | Teacher Name | Subject | Students | Notes Published (This Week) | Avg Student Score | Engagement |
     |--------------|---------|----------|----------------------------|-------------------|------------|
     | Mrs. Sharma | Biology | 120 | 5 | 76% | 🟢 High |
     | Mr. Patel | Math | 150 | 3 | 68% | 🟢 High |
     | Ms. Gupta | English | 100 | 1 | 72% | 🟡 Medium |
     | Mr. Singh | Physics | 80 | 0 | 64% | 🔴 Low ⚠️ |
   - Identifies Mr. Singh as low-engagement teacher
   - Sends reminder: "Please ensure regular content updates for students"

#### Afternoon Tasks (2:00 PM - 3:00 PM)
3. **Manage School Years**
   - Navigates to "School Years" section
   - Views:
     - 2024-2025 (Current) ✓
     - 2025-2026 (Upcoming - Draft)
   - Creates new academic year:
     - Name: "2025-2026"
     - Start Date: April 1, 2025
     - End Date: March 31, 2026
     - Status: Draft

4. **User Management**
   - Clicks "Users" → "Add New User"
   - Creates new teacher account:
     - Name: Dr. Joshi
     - Email: joshi@school.com
     - Role: Teacher
     - Subjects: Chemistry, Physics
   - System sends welcome email with login credentials

### Weekly Cycle

#### Sunday (8:00 PM)
5. **Weekly Admin Report**
   - Email arrives: "KnowSynch System Report - Week of Dec 23-29"
   - Report contains:
     - **System-wide Metrics**:
       - Total active users: 2278/2450 (93%)
       - Tasks completed: 45,600 (↑ 8% from last week)
       - Average completion rate: 87%
       - System uptime: 99.9%
     - **Teacher Performance**:
       - Notes published: 180 (avg 3.6 per teacher)
       - Tests created: 95
       - High-engagement teachers: 38 (76%)
       - Low-engagement teachers: 12 (24%) ⚠️
     - **Student Performance**:
       - Average test score: 74% (↑ 2% from last week)
       - Students at risk (<60%): 85 (7%)
       - Students excelling (>90%): 180 (15%)
     - **Subject-wise Trends**:
       - Top performing: Biology (78% avg)
       - Needs improvement: Physics (68% avg)
     - **Parent Engagement**:
       - Parents actively checking reports: 87%
       - Parents not engaged: 13% (need outreach)

### User Journey Map

```
Login → System Dashboard → Monitor Active Users
  ↓
Review Teacher Activity → Identify Low-Engagement Teachers → Send Reminders
  ↓
Manage School Years → Create New Academic Year → Assign Teachers
  ↓
User Management → Create Teacher/Student Accounts → Assign Roles
  ↓
Sunday Evening → Receive Weekly System Report → Plan Interventions
```

### Feature Requirements

#### Must Have
- [ ] System-wide dashboard with real-time metrics
- [ ] Teacher management (add/edit/deactivate)
- [ ] Student management (bulk import/export)
- [ ] School year management
- [ ] User role assignment (teacher/student/parent/admin)
- [ ] Weekly system analytics report
- [ ] Activity logs for auditing

#### Nice to Have
- [ ] Custom report builder
- [ ] Integration with student information system (SIS)
- [ ] Billing module for premium features
- [ ] System health monitoring dashboard
- [ ] Automated backup scheduling

---

## Office Staff Persona

### Profile
**Name**: Ms. Priya Desai (28 years old, Administrative Coordinator)
- Manages onboarding for 42 teachers and 1,847 students
- Handles daily enrollment requests and teacher-subject assignments
- Works closely with Content Admin for subject availability
- Years of experience: 5 years in educational administration
- Goals: Streamline onboarding, ensure all students have assigned teachers, maintain accurate records

### Daily Workflow

#### Morning (9:00 AM - 12:00 PM)
1. **Review Dashboard**
   - Login to Office Staff portal
   - Dashboard shows:
     - **Active Teachers**: 42
     - **Total Students**: 1,847
     - **Fully Enrolled Students**: 1,820 (98.5%)
     - **Pending Enrollments**: 27 (1.5%) ⚠️
     - **Teachers Pending Subjects**: 3 ⚠️
     - **Missing Parent Links**: 12 ❌

2. **Today's Tasks**
   - **High Priority**:
     - Onboard new teacher Mrs. Jain (English)
     - Review 5 student self-registration requests
     - Assign teachers to 27 pending enrollment requests
     - Link 12 missing parent accounts

3. **Teacher Onboarding Workflow**
   - New hire: Mrs. Priya Jain (English teacher)
   - Step 1: Create teacher account
     - Name: Mrs. Priya Jain
     - Email: priya.jain@school.edu
     - Generate temporary password
     - Assign role: Teacher
   - Step 2: Assign subjects
     - Navigate to "Assign Subjects to Teacher"
     - Select: English Literature, English Grammar
     - Confirm assignment
   - Step 3: Upload credentials
     - Upload teaching certificate (PDF)
     - Upload ID proof (PDF)
     - Mark verification status: Pending Admin Approval
   - Step 4: System sends welcome email
     - Email contains login credentials
     - Link to teacher portal
     - Onboarding checklist
   - Step 5: Admin approval required
     - Office Staff marks: Ready for Admin Review
     - Admin receives notification
     - Admin activates account after verification

#### Afternoon (1:00 PM - 5:00 PM)
4. **Student Self-Registration Review**
   - **Enrollment Request #142**:
     - Student: Rahul Kumar (Grade 10)
     - Self-registered this morning
     - Selected subjects:
       - Mathematics ✓
       - Physics ✓
       - Chemistry ✓
       - Biology ✓
       - English ✓
     - Status: Awaiting teacher assignment

   - **Office Staff Actions**:
     - Step 1: Verify student information
       - Check grade level: 10th ✓
       - Check contact info: Valid ✓
       - Check payment status: Paid ✓
     - Step 2: Assign teachers to subjects
       - Mathematics → Mr. Anil Kumar (Grade 10, Section A)
       - Physics → Mrs. Anjali Reddy (Grade 10, Section A)
       - Chemistry → Mr. Vikram Singh (Grade 10, Section A)
       - Biology → Dr. Meera Patel (Grade 10, Section A)
       - English → Mrs. Priya Jain (Grade 10, Section A)
     - Step 3: Link parent account
       - Search for parent: Mr. Suresh Kumar (email: suresh.kumar@email.com)
       - Link parent to Rahul Kumar
       - Send notification to parent
     - Step 4: Complete enrollment
       - Mark enrollment as: Fully Enrolled ✓
       - System sends notifications:
         - To Rahul: "Welcome! You're now enrolled in all subjects."
         - To all 5 teachers: "New student Rahul Kumar added to your class."
         - To parent: "Rahul is now enrolled. Teachers assigned."

5. **Bulk Operations - Academic Year Start**
   - Upload CSV file with 500 new students
   - Map columns: Name, Email, Grade, Parent Email
   - System creates student accounts in bulk
   - Office Staff then:
     - Assigns students to sections (10A, 10B, 10C)
     - Assigns teachers per section
     - Links parents using email matching
     - Generates verification report

6. **Handle Mid-Year Transfer**
   - Student: Neha Sharma transferring from another school
   - Office Staff:
     - Creates student account manually
     - Enrolls in Grade 9 subjects
     - Assigns to teachers
     - Contacts previous school for records
     - Uploads transfer certificate
     - Links parent account
     - Marks as: Transfer Student (for tracking)

### Weekly Cycle

#### End of Week (Friday 5:00 PM)
7. **Generate Reports**
   - **Daily Onboarding Summary**:
     - Teachers registered this week: 2
     - Students enrolled this week: 23
     - Enrollment requests processed: 35
   - **Teacher Assignment Overview**:
     - Mathematics: 4 teachers, 487 students
     - Physics: 3 teachers, 412 students
     - (Complete breakdown by subject)
   - **Pending Enrollment Requests**:
     - 27 students awaiting teacher assignment
     - 12 students missing parent links
   - **Academic Year Readiness** (if approaching term start):
     - 98.5% students fully enrolled ✓
     - 1.5% pending (27 students) ⚠️
     - Action needed: Assign teachers to pending students

### User Journey Map

```
Login → Dashboard → Review Pending Tasks
  ↓
Teacher Onboarding → Create Account → Assign Subjects → Upload Credentials → Send to Admin
  ↓
Student Registration Review → Verify Info → Assign Teachers → Link Parent → Complete Enrollment
  ↓
Bulk Operations → CSV Import → Map Fields → Assign Teachers → Link Parents → Verify
  ↓
End of Week → Generate Reports → Identify Gaps → Plan Next Week
```

### Feature Requirements

#### Must Have
- [ ] Teacher onboarding workflow (account creation, subject assignment, credential upload)
- [ ] Student self-registration review queue
- [ ] Teacher assignment interface (assign teacher to student-subject pairs)
- [ ] Parent linking tool (search and link parents to students)
- [ ] Bulk import/export (CSV for teachers and students)
- [ ] Enrollment status tracking (Fully Enrolled, Pending, Missing Parent)
- [ ] Dashboard with key metrics (Active Teachers, Total Students, Pending Enrollments)
- [ ] Task list with priorities (High/Medium/Low)
- [ ] Quick actions (Onboard Teacher, Review Enrollments, Assign Teachers, Link Parent)

#### Nice to Have
- [ ] Automated email templates for onboarding
- [ ] Student photo upload
- [ ] Document verification checklist
- [ ] Transfer student tracking
- [ ] Historical enrollment data (year-over-year)
- [ ] Search and filter (by grade, section, subject)

### Pain Points Addressed
- **Manual enrollment errors**: Verification steps ensure accuracy
- **Missing teacher assignments**: Dashboard highlights pending enrollments
- **Parent communication gaps**: Automatic parent linking and notifications
- **Bulk operations overhead**: CSV import reduces manual entry
- **Lost student records**: Centralized document management

### Interaction with Other Personas

**With Teachers**:
- Office Staff creates teacher accounts → Teachers receive login credentials
- Office Staff assigns subjects → Teachers see subjects in their portal
- Office Staff enrolls students → Teachers get notifications about new students

**With Students**:
- Students self-register → Office Staff reviews and completes enrollment
- Office Staff assigns teachers → Students can now access content from assigned teachers
- Office Staff links parents → Students' parents can now monitor progress

**With Content Admin**:
- Content Admin creates new subject → Office Staff can now assign it to teachers and students
- Office Staff reports curriculum gaps → Content Admin addresses

**With Admin**:
- Office Staff marks teacher for approval → Admin reviews and activates
- Admin sets enrollment policies → Office Staff follows policies
- Office Staff generates reports → Admin monitors system health

---

## Content Admin Persona

### Profile
**Name**: Dr. Rajesh Sharma (42 years old, Curriculum Director)
- Manages curriculum for 28 subjects across the school
- Oversees content quality for 1,247 notes/concepts
- Reviews content change requests from 42 teachers
- Defines curriculum standards and learning objectives
- Years of experience: 18 years in education, 8 in curriculum design
- Goals: Maintain content quality, ensure curriculum coverage, enable teacher autonomy with oversight

### Daily Workflow

#### Morning (9:00 AM - 12:00 PM)
1. **Review Dashboard**
   - Login to Content Admin portal
   - Dashboard shows:
     - **Total Subjects**: 28
     - **Active Subjects**: 26
     - **Pending Approvals**: 7 pull requests ⚠️
     - **Notes Under Review**: 12
     - **Content Items**: 1,247
     - **Teachers Requesting Changes**: 5

2. **Subject Health Overview**
   - **Mathematics**: 156 notes, 98% curriculum coverage, High engagement ✓ (Excellent)
   - **Physics**: 134 notes, 95% curriculum coverage, Good engagement ✓ (Excellent)
   - **Biology**: 142 notes, 88% curriculum coverage, Average engagement (Good)
   - **Data Science**: 45 notes, 62% curriculum coverage, Low engagement ⚠️ (Needs Attention)
   - **Environmental Science**: 28 notes, 55% curriculum coverage, Very low engagement ❌ (Needs Attention)

3. **Content Quality Alerts**
   - ⚠️ Environmental Science has 45% curriculum gaps - review needed
   - ⚠️ 12 notes in Biology have not been updated in over 6 months
   - 🚨 Data Science subject has very low student engagement (18%)
   - ⚠️ 5 change requests are pending for more than 3 days

#### Afternoon (1:00 PM - 5:00 PM)
4. **Review Pull Request #127** (Git-Style Workflow)

   **PR Details**:
   - **Title**: "Add Real-World Examples to Quadratic Equations"
   - **Author**: Mr. Anil Kumar (Mathematics Teacher)
   - **Status**: Open (submitted 2 hours ago)
   - **Description**: "Students have been asking for more practical applications. This PR adds:
     - 5 real-world examples (projectile motion, profit optimization, area problems)
     - Step-by-step solutions with diagrams
     - Practice problems for each example"
   - **Affected Students**: 142 students (Grade 10 Mathematics)
   - **Branch**: `teacher/anil-kumar/quadratic-updates` → `main`

   **Files Changed**:
   - `mathematics/algebra/quadratic-equations.md` (Modified: +62 lines, -8 lines)
   - `mathematics/algebra/quadratic-practice-problems.md` (Added: +25 lines)

   **Commits**:
   - `a7f3b2c` - "Add real-world examples section to quadratic equations" (2 hours ago)
   - `d4e9f1a` - "Add practice problems for real-world applications" (1 hour ago)

   **Dr. Sharma's Review Process**:

   **Step 1: Open PR in review interface**
   - Views Git-style diff viewer
   - Sees side-by-side comparison:
     - **Left (Old)**: Line 44: "Quadratic equations are used in many fields of mathematics and science."
     - **Right (New)**: Line 44: "Quadratic equations appear everywhere in real life! Here are practical examples:"
     - **Right (New)**: Line 46: "### Example 1: Projectile Motion 🏀"
     - **Right (New)**: Line 48: "When you throw a basketball, its height follows a quadratic equation:"
     - **Right (New)**: Line 49: "h(t) = -5t² + 20t + 2"

   **Step 2: Add inline comment**
   - Dr. Sharma clicks on line 49
   - Adds comment: "Great addition! Could you add the metric units explanation? Some students might get confused about the -5 coefficient representing gravity."
   - Comment appears in thread

   **Step 3: Teacher responds**
   - 5 minutes later, Mr. Anil Kumar replies to comment:
     - "Good point! I'll add a note explaining that -5 comes from ½ × gravity (10 m/s²). Will push a new commit with this change."
   - Mr. Anil Kumar pushes new commit:
     - `f3g4h5i` - "Add gravity explanation for projectile motion" (just now)

   **Step 4: Review updated content**
   - Dr. Sharma refreshes PR
   - Sees new commit in commit history
   - Views updated diff - explanation now included ✓

   **Step 5: Approve and merge**
   - Dr. Sharma adds review comment: "Excellent work! The real-world examples will really help students connect theory to practice. Approving for merge."
   - Clicks **"Approve & Merge"** button
   - System creates merge commit with 2 parents:
     - Parent 1: Current `main` branch HEAD
     - Parent 2: Teacher's branch HEAD
   - Merge commit message: "Merge PR #127: Add real-world examples to quadratic equations"
   - Changes go live immediately
   - All 142 students now see updated content
   - Notifications sent:
     - To Mr. Anil Kumar: "Your PR #127 was approved and merged by Dr. Sharma"
     - To all 142 students: "Updated content available: Quadratic Equations now includes real-world examples!"

5. **Reject Pull Request #134** (Quality Issues)

   **PR Details**:
   - **Title**: "Update Cell Division notes"
   - **Author**: New teacher, incomplete explanation
   - **Issue**: Missing key concepts, grammatical errors

   **Dr. Sharma's Actions**:
   - Adds multiple inline comments pointing out issues
   - Clicks **"Request Changes"** button
   - Overall comment: "Thank you for the contribution! However, there are some areas that need improvement:
     1. The prophase description is incomplete (missing chromatin condensation)
     2. Please correct the grammatical errors marked inline
     3. Add a diagram showing the PMAT phases
     Please address these issues and I'll re-review."
   - Status changes to: "Changes Requested" (yellow badge)
   - Teacher receives notification to revise

6. **Content Refactoring - Monthly Audit**
   - Reviews Biology subject (142 notes)
   - Identifies issues:
     - 12 notes not updated in 6+ months
     - 3 duplicate topics (cell division explained in 3 different notes)
     - Inconsistent formatting across notes
   - **Actions Taken**:
     - Creates refactoring PR (Content Admin can commit directly)
     - Merges duplicate content into single comprehensive note
     - Updates formatting to match style guide
     - Adds "Last Updated" metadata
     - Publishes changes
     - Notifies affected teachers of updates

7. **Create New Subject - Machine Learning Fundamentals**
   - Content Admin exclusive feature
   - Step 1: Create subject
     - Name: "Machine Learning Fundamentals"
     - Slug: `machine-learning/fundamentals`
     - Description: "Introduction to ML concepts for high school students"
     - Grade Level: 11-12
     - Prerequisites: Basic Python, Statistics
   - Step 2: Define curriculum standards
     - Learning Objectives:
       1. Understand supervised vs unsupervised learning
       2. Implement basic classification algorithms
       3. Evaluate model performance
       4. Apply ML to real-world problems
     - Estimated completion time: 40 hours
     - Assessment criteria defined
   - Step 3: Create initial branch structure
     - Creates `main` branch for subject
     - Creates folder structure:
       - `machine-learning/fundamentals/introduction`
       - `machine-learning/fundamentals/supervised-learning`
       - `machine-learning/fundamentals/unsupervised-learning`
   - Step 4: Make subject available
     - Publishes subject to catalog
     - Office Staff can now assign teachers to this subject
     - Students can now enroll in this subject
     - Teachers assigned can create content via PRs

### Git-Like Content Workflow (Detailed)

#### Scenario: Teacher wants to add new content

**Step 1: Teacher creates branch**
```
Teacher's Action:
- Creates new branch from main: "teacher/meera-patel/cell-division-diagrams"
- Branch points to current main HEAD
```

**Step 2: Teacher makes changes**
```
Teacher commits:
- Commit SHA: abc123
- Message: "Add detailed cell division diagrams"
- Changes: +45 lines in biology/cell-biology/cell-division.md
- Adds 3 images to content
```

**Step 3: Teacher creates Pull Request**
```
PR Created:
- Source: teacher/meera-patel/cell-division-diagrams
- Target: main
- Title: "Add detailed cell division diagrams"
- Description: "Added 3 detailed diagrams showing mitosis phases"
- Affected students: 180 (all Biology students)
```

**Step 4: Content Admin reviews**
```
Content Admin sees:
- PR appears in "Pending Approvals" (7 → 8)
- Opens PR #135
- Views diff:
  - Old (main): Text-only description
  - New (branch): Text + 3 diagrams
- Sees visual diff of markdown changes
```

**Step 5: Inline comment**
```
Content Admin comments on line 67:
"Could you add labels to the chromosomes in diagram 2? It would help students identify them during metaphase."
```

**Step 6: Teacher responds**
```
Teacher:
- Adds new commit to same branch
- Commit SHA: def456
- Message: "Add chromosome labels to diagram 2"
- Pushes to branch
- PR automatically updates with new commit
```

**Step 7: Approve and merge**
```
Content Admin:
- Reviews new commit
- Approves PR
- Merge creates commit with 2 parents:
  - main branch HEAD (old)
  - teacher branch HEAD (new)
- main branch advances
- Published content updated
- Students see new diagrams immediately
```

#### Git Operations Behind the Scenes

**Data Stored in MongoDB**:

1. **Commit abc123**:
```javascript
{
  commit_sha: "abc123",
  branch: "teacher/meera-patel/cell-division-diagrams",
  message: "Add detailed cell division diagrams",
  author: ObjectId("meera_patel_id"),
  timestamp: "2024-03-20T14:00:00Z",
  parent_commits: [ObjectId("previous_commit")],
  changes: [
    {
      note_slug: "biology/cell-biology/cell-division",
      action: "modified",
      content_snapshot: "# Cell Division\n\n...(with diagrams)...",
      diff: { insertions: 45, deletions: 0 }
    }
  ]
}
```

2. **Pull Request #135**:
```javascript
{
  pr_number: 135,
  source_branch: "teacher/meera-patel/cell-division-diagrams",
  target_branch: "main",
  commits: [ObjectId("abc123"), ObjectId("def456")],
  comments: [
    {
      author: ObjectId("dr_sharma_id"),
      line: 67,
      body: "Could you add labels to the chromosomes...",
      resolved: true
    }
  ],
  status: "merged",
  merged_at: "2024-03-20T15:30:00Z"
}
```

3. **Published Content (students see)**:
```javascript
{
  note_slug: "biology/cell-biology/cell-division",
  published_version: {
    commit_id: ObjectId("merge_commit_id"),
    content: "# Cell Division\n\n...(final version with diagrams)...",
    published_at: "2024-03-20T15:30:00Z"
  }
}
```

### Weekly Cycle

#### Sunday Evening (8:00 PM)
8. **Weekly Content Review Report**
   - Email arrives: "Content Admin Weekly Summary"
   - Report contains:
     - **PRs Reviewed**: 23 (18 approved, 3 changes requested, 2 rejected)
     - **Average Review Time**: 36 hours (under 48-hour target ✓)
     - **Content Approval Rate**: 78% (indicates good teacher-admin alignment)
     - **New Content Published**: 47 notes/updates
     - **Subjects Needing Attention**: 2 (Data Science, Environmental Science)
     - **Teacher Contribution Leaderboard**:
       1. Mr. Anil Kumar: 8 PRs merged, 127 lines added
       2. Dr. Meera Patel: 6 PRs merged, 98 lines added
       3. Mrs. Anjali Reddy: 5 PRs merged, 76 lines added
     - **Content Quality Score**: 4.2/5.0 (based on student engagement and completion)
     - **Pending Actions**:
       - 7 open PRs need review
       - Data Science curriculum at 62% coverage (target: 80%)
       - Environmental Science engagement at 18% (needs content refresh)

### User Journey Map

```
Login → Dashboard → Review Subject Health → Identify Issues
  ↓
Open Pending PR → View Diff → Add Inline Comments → Request Changes OR Approve
  ↓
Teacher Responds → Pushes New Commit → PR Updated → Re-review
  ↓
Approve & Merge → Content Goes Live → Students Notified → Track Impact
  ↓
Monthly Audit → Identify Low-Performing Content → Refactor → Republish
  ↓
Create New Subject → Define Standards → Publish to Catalog → Enable Enrollment
  ↓
Sunday → Receive Weekly Report → Plan Next Week → Identify Teacher Training Needs
```

### Feature Requirements

#### Must Have
- [ ] Git-style pull request workflow (branches, commits, merges)
- [ ] Diff viewer (side-by-side or unified, line-by-line comparison)
- [ ] Inline comment threads (comment on specific lines, resolve discussions)
- [ ] PR status management (draft, open, approved, changes requested, rejected, merged)
- [ ] Commit history tracking (full audit trail with SHA hashes)
- [ ] Subject catalog management (create, edit, archive subjects)
- [ ] Curriculum standards definition (learning objectives, prerequisites, assessment criteria)
- [ ] Content quality dashboard (engagement metrics, coverage %, performance scores)
- [ ] Subject health overview (excellent, good, needs attention status)
- [ ] Content refactoring tools (merge duplicates, update formatting, reorganize structure)
- [ ] Version history (git log for any note, view any previous version)
- [ ] Rollback capability (revert to any previous commit)

#### Nice to Have
- [ ] Merge conflict resolution UI (when two teachers edit same content)
- [ ] Branch preview (preview changes before merging)
- [ ] Content templates (standardized note structure)
- [ ] AI-powered content suggestions (grammar check, readability score)
- [ ] Bulk approval workflow (approve multiple PRs at once)
- [ ] Teacher performance analytics (response time, approval rate)
- [ ] Student feedback integration (students can flag issues in content)

### Pain Points Addressed
- **Content quality inconsistency**: Review process ensures all content meets standards
- **Lack of version control**: Git-like architecture provides complete history
- **Teacher autonomy vs oversight**: PRs enable teacher freedom with admin review
- **Merge conflicts**: System detects when two teachers edit same content
- **Lost content changes**: Every commit preserved, can recover any version
- **Curriculum gaps**: Dashboard highlights subjects needing attention
- **Slow review process**: Inline comments speed up feedback loop

### Interaction with Other Personas

**With Teachers**:
- Teachers create content PRs → Content Admin reviews and provides feedback
- Content Admin requests changes → Teachers receive inline comments, revise, and resubmit
- Content Admin approves PR → Teachers notified, changes go live
- Content Admin creates new subject → Teachers can be assigned to teach it

**With Students**:
- Content Admin publishes updated content → Students see changes immediately
- Students flag content issues → Content Admin investigates and fixes
- Content Admin ensures curriculum coverage → Students have complete learning path

**With Office Staff**:
- Content Admin creates new subject → Office Staff can assign it to teachers and students
- Office Staff reports curriculum gaps → Content Admin addresses by creating content or PRs

**With Admin**:
- Content Admin reports on system-wide content health → Admin monitors quality metrics
- Admin monitors Content Admin activity and approval rates → Ensures timely reviews

---

## Cross-Persona Interactions

### Scenario 1: New Note Publication Workflow

```
TEACHER (Mrs. Sharma)
  ↓ Creates Biology note "Cell Division"
  ↓ Publishes and unlocks for Section A students

SYSTEM
  ↓ Creates notification for 30 students
  ↓ Sends email to 30 parents
  ↓ Creates "New Note Available" task for each student
  ↓ Logs activity in teacher's weekly report

STUDENT (Arjun)
  ↓ Receives notification "New Biology note unlocked"
  ↓ Opens note, reads content, highlights key concepts
  ↓ Task marked as "Started"

PARENT (Mr. Kumar)
  ↓ Receives email "Mrs. Sharma unlocked a new Biology note"
  ↓ Checks parent dashboard to confirm Arjun accessed it

ADMIN (Dr. Verma)
  ↓ Dashboard shows "Notes published today: +1"
  ↓ Mrs. Sharma's engagement metric increases
```

### Scenario 2: Missed Task Escalation

```
STUDENT (Arjun)
  ↓ Has Chemistry flashcard task due at 7:00 PM
  ↓ Doesn't complete by deadline

SYSTEM (7:01 PM)
  ↓ Moves task to "Missed Tasks" list
  ↓ Sends notification to Arjun "You missed Chemistry review"
  ↓ Sends urgent notification to parent
  ↓ Updates Arjun's weekly metrics (tasks missed +1)

PARENT (Mr. Kumar - 7:05 PM)
  ↓ Receives WhatsApp alert "⚠️ Arjun missed Chemistry review"
  ↓ Calls Arjun to discuss
  ↓ Arjun completes task later (still marked as "missed" but completed)

TEACHER (Mrs. Sharma - Next Day)
  ↓ Views student report, sees Arjun missed Chemistry task
  ↓ Notes pattern: 3 Chemistry misses this week
  ↓ Sends message to parent suggesting extra help

ADMIN (Dr. Verma - Weekly Report)
  ↓ Sees Chemistry has 15% higher miss rate than other subjects
  ↓ Discusses with Mrs. Sharma about content difficulty
```

### Scenario 3: Low Performance Intervention

```
STUDENT (Ravi - Multiple Failed Tests)
  ↓ Scores 40% on Physics test
  ↓ Scores 35% on next Physics test
  ↓ Has 22 missed tasks total

SYSTEM
  ↓ Flags Ravi as "At Risk" (score <60%, high miss rate)
  ↓ Adds to teacher's "Students Needing Attention" list
  ↓ Sends alert to parent (immediate)
  ↓ Includes in admin's weekly report (system-wide at-risk count)

PARENT (Ravi's Father - Immediate)
  ↓ Receives email "🚨 Ravi scored below 60% on 2 consecutive tests"
  ↓ Logs into parent dashboard, sees performance trend ↓
  ↓ Contacts teacher via app messaging

TEACHER (Physics Teacher - Next Day)
  ↓ Receives message from Ravi's parent
  ↓ Views Ravi's detailed report
  ↓ Schedules one-on-one remedial session
  ↓ Assigns easier practice problems
  ↓ Monitors progress daily

ADMIN (Dr. Verma - Weekly Review)
  ↓ Sees Physics has 12 at-risk students (15% of class)
  ↓ Discusses with Physics teacher
  ↓ Decides to arrange peer tutoring program
```

---

## Notification Triggers

### Student Notifications

| Trigger Event | Timing | Channel | Priority | Example |
|---------------|--------|---------|----------|---------|
| New note unlocked | Immediate | App + Email | Medium | "Mrs. Sharma unlocked Biology: Cell Division" |
| Task due in 1 hour | 1 hour before | App | Medium | "Chemistry flashcard review due at 7:00 PM" |
| Task due in 15 min | 15 min before | App | High | "⏰ Physics quiz due in 15 minutes!" |
| Task missed | Immediate after deadline | App + Email | High | "You missed Chemistry review (due 7:00 PM)" |
| Test graded | Within 5 min of teacher grading | App | Medium | "Your Math test has been graded: 82%" |
| Weekly report ready | Sunday 8:00 PM | Email | Low | "Your weekly performance report is ready" |
| Streak milestone | When achieved | App | Low | "🎉 30-day study streak achieved!" |

### Parent Notifications

| Trigger Event | Timing | Channel | Priority | Example |
|---------------|--------|---------|----------|---------|
| Note unlocked for child | Immediate | Email + App | Low | "Biology note unlocked for Arjun" |
| Task missed | Immediate after deadline | Email + WhatsApp + App | High | "⚠️ Arjun missed Chemistry review" |
| Low test score (<60%) | Within 5 min of completion | Email + App | High | "🚨 Arjun scored 45% on Physics quiz" |
| 3 consecutive missed tasks | Immediate after 3rd | Email + WhatsApp | Urgent | "🚨 Arjun missed 3 tasks in a row" |
| Weekly report | Sunday 8:00 PM | Email | Medium | "Arjun's weekly learning report" |
| Teacher message | Immediate | App + Email | Medium | "Mrs. Sharma sent you a message about Arjun" |
| Child inactive for 2 days | 48 hours after last login | Email | Medium | "Arjun hasn't logged in for 2 days" |

### Teacher Notifications

| Trigger Event | Timing | Channel | Priority | Example |
|---------------|--------|---------|----------|---------|
| Student scores <60% | Within 5 min of test completion | App | Medium | "Ravi scored 45% on your Physics quiz" |
| 5+ students miss same task | When 5th student misses | App | High | "⚠️ 5 students missed Chemistry assignment" |
| Parent sends message | Immediate | App + Email | High | "Ravi's parent sent you a message" |
| Weekly report ready | Sunday 8:00 PM | Email | Low | "Your weekly teaching report is ready" |
| Admin announcement | When sent | App + Email | Medium | "New feature: Video upload for notes" |

### Admin Notifications

| Trigger Event | Timing | Channel | Priority | Example |
|---------------|--------|---------|----------|---------|
| System downtime | Immediate | SMS + Email | Urgent | "🚨 Server down for 5 minutes" |
| Teacher inactive 3+ days | Daily check at 9 AM | Email | Medium | "Mr. Singh hasn't logged in for 3 days" |
| 10+ students at risk | Daily check at 10 AM | Email | High | "15 students scored <60% this week" |
| Weekly report | Sunday 8:00 PM | Email | Low | "System-wide weekly report" |
| New user registration | Immediate | App | Low | "New teacher registered: Dr. Joshi" |

---

## Reporting Requirements

### Student Weekly Report

**Delivered**: Sunday 8:00 PM via Email
**Recipients**: Student + Parent

**Sections**:
1. **Performance Summary**
   - Tasks completed vs total (percentage + trend)
   - Average test score (percentage + trend)
   - Study time (hours:minutes + vs target)
   - Current streak (days)

2. **Subject-wise Breakdown** (for each subject)
   - Tasks completed/total
   - Tasks missed
   - Average score
   - Status indicator (🟢/🟡/🔴)
   - Comparison to last week

3. **Behavioral Insights**
   - Most productive time of day
   - Subjects with most missed tasks
   - Revision adherence rate
   - Login frequency

4. **Actionable Recommendations**
   - Subjects needing attention (with icons ⚠️)
   - Subjects showing improvement (with icons ✓)
   - Suggested study time adjustments
   - Motivational message based on performance

**Example Email Subject**: "Your Weekly Learning Report - Week of Dec 23-29"

---

### Teacher Weekly Report

**Delivered**: Sunday 8:00 PM via Email
**Recipients**: Teacher

**Sections**:
1. **Students Overview**
   - Total students taught
   - Active students (logged in this week)
   - Inactive students (didn't log in)

2. **Performance by Subject** (for each subject taught)
   - Number of students
   - Average score (percentage + trend)
   - Task completion rate
   - Students below 60% (at-risk count)
   - Students above 90% (high-performers)

3. **Engagement Metrics**
   - Notes published this week
   - Tests created this week
   - Student questions answered
   - Average response time

4. **Student Alerts**
   - At-risk students list (name, score, missed tasks)
   - Top performers list (name, score, streak)
   - Students showing improvement
   - Students showing decline

5. **Content Performance**
   - Most accessed notes
   - Least accessed notes (may need improvement)
   - Average time spent on each note
   - Test difficulty analysis (average scores per test)

**Example Email Subject**: "Your Weekly Teaching Report - 120 Students, Avg 76%"

---

### Parent Weekly Report

**Delivered**: Sunday 8:00 PM via Email
**Recipients**: Parent

**Sections**:
1. **Child's Performance Summary**
   - Tasks completion rate (with trend)
   - Average test score (with trend)
   - Study time (with target comparison)
   - Streak and consistency

2. **Subject-wise Health Check**
   - Table with all subjects showing:
     - Subject name
     - Teacher name
     - Score average
     - Tasks missed
     - Status (🟢/🟡/🔴)

3. **Attendance & Engagement**
   - Days logged in (out of 7)
   - Average daily study time
   - Peak study hours
   - Revision adherence

4. **Areas of Concern** (if any)
   - Subjects with declining performance
   - Missed task patterns
   - Low test scores (<60%)

5. **Positive Highlights**
   - Subjects with improvement
   - Achievements (streaks, perfect scores)
   - Teacher commendations

6. **Recommended Actions**
   - Specific suggestions (e.g., "Consider extra Chemistry help")
   - Contact teacher links
   - Resource recommendations

**Example Email Subject**: "Arjun's Weekly Report - 84% Tasks Completed, 78% Avg Score"

---

### Admin Weekly Report

**Delivered**: Sunday 8:00 PM via Email
**Recipients**: Admin(s)

**Sections**:
1. **System-wide Metrics**
   - Total active users (students/teachers/parents)
   - New registrations this week
   - Tasks completed (total + trend)
   - Average completion rate
   - System uptime percentage

2. **Teacher Performance**
   - Notes published (total + per teacher average)
   - Tests created (total + per teacher average)
   - High-engagement teachers (count + percentage)
   - Low-engagement teachers (count + list)
   - Teacher login rate

3. **Student Performance**
   - Average test score across all subjects (trend)
   - Students at risk (<60%) - count + percentage
   - Students excelling (>90%) - count + percentage
   - Task completion rate (trend)

4. **Subject-wise Trends**
   - Top performing subject (avg score)
   - Lowest performing subject (avg score)
   - Most engaged subject (task completion rate)
   - Subjects needing intervention

5. **Parent Engagement**
   - Parents actively checking reports (percentage)
   - Parents not engaged (count + list)
   - Parent-teacher messages sent

6. **System Health**
   - Server uptime
   - API response times
   - Database size
   - Error rate

7. **Alerts & Action Items**
   - Teachers inactive for 3+ days
   - Subjects with >10% at-risk students
   - System errors or downtimes
   - Pending user approvals

**Example Email Subject**: "KnowSynch System Report - 2278 Active Users, 87% Completion Rate"

---

## Key Performance Indicators (KPIs)

### Student KPIs
- ✅ Task completion rate (target: >85%)
- ✅ Average test score (target: >75%)
- ✅ Revision adherence rate (target: >90%)
- ✅ Study streak (days)
- ✅ Weekly study time (target: 15 hours for 10th grade)
- ✅ Missed tasks per week (target: <5)

### Teacher KPIs
- ✅ Student average performance (target: >75%)
- ✅ Notes published per week (target: >3)
- ✅ Student engagement rate (students active/total) (target: >90%)
- ✅ At-risk student percentage (target: <10%)
- ✅ Response time to student queries (target: <24 hours)

### Parent KPIs (Engagement)
- ✅ Report open rate (target: >90%)
- ✅ Login frequency (target: >3 times/week)
- ✅ Response to missed task alerts (target: <1 hour)

### Admin KPIs
- ✅ System uptime (target: >99.5%)
- ✅ Teacher engagement rate (target: >85%)
- ✅ Student active rate (target: >95%)
- ✅ Average system-wide test score (target: >75%)
- ✅ Parent engagement rate (target: >85%)

---

---

## Git-Like Content Management

### Overview
KnowSynch implements a **true Git-inspired architecture** for managing educational content, providing complete version control, branching, pull requests, and merge capabilities - all stored in MongoDB.

### Core Concepts

#### Repositories = Subjects
Each subject (Mathematics, Physics, Biology, etc.) is a **repository** containing all its educational content.

```javascript
Subject (Repository):
- mathematics/
  - algebra/quadratic-equations.md
  - algebra/linear-equations.md
  - geometry/triangles.md
- Default branch: main (published content students see)
- Other branches: teacher/*, staging, development
```

#### Branches = Content Versions
Teachers work on separate branches to develop content without affecting published material.

**Branch Types**:
- `main` - Published content (students see this)
- `teacher/anil-kumar/quadratic-updates` - Teacher's working branch
- `staging` - Pre-release testing
- `production` - (optional) separate from main

**Branch Workflow**:
```
main (published)
  ↓
teacher creates branch: teacher/anil-kumar/quadratic-updates
  ↓
teacher makes changes, commits
  ↓
teacher creates Pull Request: branch → main
  ↓
Content Admin reviews, approves
  ↓
Changes merged into main
  ↓
Students see updated content
```

#### Commits = Content Snapshots
Every change is an immutable commit with full content snapshot.

```javascript
Commit Object:
{
  commit_sha: "a7f3b2c8d9e1f2g3",  // Unique hash
  author: "Mr. Anil Kumar",
  timestamp: "2024-03-20T12:00:00Z",
  message: "Add real-world examples to quadratic equations",
  parent_commits: [previous_commit_sha],  // Git history
  changes: [
    {
      note_slug: "mathematics/algebra/quadratic-equations",
      action: "modified",  // or "created", "deleted"
      content_snapshot: "# Quadratic Equations\n\n...(full content)...",
      diff: {
        additions: 62,
        deletions: 8,
        hunks: [/* line-by-line changes */]
      }
    }
  ]
}
```

#### Pull Requests = Change Proposals
Teachers submit PRs to merge their changes into published content.

```javascript
Pull Request Object:
{
  pr_number: 127,
  title: "Add Real-World Examples to Quadratic Equations",
  source_branch: "teacher/anil-kumar/quadratic-updates",
  target_branch: "main",
  commits: [commit_1, commit_2],  // All commits in this PR
  changed_files: [
    {
      file_path: "mathematics/algebra/quadratic-equations.md",
      action: "modified",
      additions: 62,
      deletions: 8
    }
  ],
  comments: [
    {
      author: "Dr. Sharma",
      line: 49,
      body: "Could you add metric units explanation?",
      resolved: true
    }
  ],
  status: "merged",  // or "open", "changes_requested", "rejected"
  merged_at: "2024-03-20T14:30:00Z"
}
```

### Git Operations in KnowSynch

#### 1. Create Branch (`git checkout -b`)
```javascript
Teacher Action: "Create new branch"
System:
1. Copy current main branch's note tree
2. Create new branch document:
   {
     branch_name: "teacher/anil-kumar/quadratic-updates",
     head_commit: current_main_head,  // Points to main's latest commit
     created_from: "main",
     note_tree: { /* copy of main's notes */ }
   }
3. Teacher now works on this branch without affecting main
```

#### 2. Commit Changes (`git commit`)
```javascript
Teacher Action: "Save changes"
System:
1. Generate commit SHA (hash of content + timestamp + author)
2. Create commit document with full content snapshot
3. Update branch HEAD to point to new commit
4. Update note_tree to reference new commit
5. Store parent commit reference for history
```

#### 3. Create Pull Request (`gh pr create`)
```javascript
Teacher Action: "Request to publish changes"
System:
1. Compare source branch vs target branch (git diff)
2. Compute changed files and line-by-line diffs
3. Create PR document with all metadata
4. Notify Content Admin (appears in "Pending Approvals")
5. Enable inline commenting on specific lines
```

#### 4. Review and Comment
```javascript
Content Admin Action: "Review PR"
System:
1. Display diff viewer (side-by-side or unified)
2. Show color-coded additions (green) and deletions (red)
3. Enable inline comments on specific lines
4. Support threaded discussions
5. Track resolved/unresolved comments
```

#### 5. Merge Pull Request (`git merge`)
```javascript
Content Admin Action: "Approve & Merge"
System:
1. Check for merge conflicts
2. Create merge commit with 2 parents:
   - Parent 1: Target branch (main) HEAD
   - Parent 2: Source branch HEAD
3. Update main branch HEAD to merge commit
4. Update published content (content_notes_index)
5. Notify teacher and all affected students
6. Mark PR as "merged"
```

#### 6. View History (`git log`)
```javascript
User Action: "View note history"
System:
1. Start from current commit on branch
2. Traverse parent commits recursively
3. Display timeline:
   - Commit SHA (first 7 chars)
   - Author
   - Timestamp
   - Commit message
   - Files changed
4. Allow viewing any previous version
```

#### 7. Revert Changes (`git revert`)
```javascript
Content Admin Action: "Rollback to previous version"
System:
1. Find target commit by SHA
2. Extract content snapshot from that commit
3. Create new commit with old content (revert commit)
4. Update branch HEAD
5. Publish reverted content
6. Notify affected users
```

### MongoDB Collections for Git Architecture

#### Collection: `subjects` (Repositories)
```javascript
{
  _id: ObjectId("subject_001"),
  name: "Mathematics",
  slug: "mathematics",
  default_branch: "main",
  branches: ["main", "teacher/anil-kumar/updates", "staging"],
  settings: {
    require_pr_approval: true,
    protected_branches: ["main", "production"]
  }
}
```

#### Collection: `content_branches`
```javascript
{
  _id: ObjectId("branch_001"),
  subject_id: ObjectId("subject_001"),
  branch_name: "main",
  head_commit_id: ObjectId("commit_127"),  // Latest commit (HEAD pointer)
  note_tree: {
    "algebra/quadratic-equations": ObjectId("commit_127"),
    "algebra/linear-equations": ObjectId("commit_98"),
    "geometry/triangles": ObjectId("commit_45")
  },
  status: "active",  // or "merged", "abandoned"
  is_protected: true  // Can't force push to main
}
```

#### Collection: `content_commits`
```javascript
{
  _id: ObjectId("commit_127"),
  subject_id: ObjectId("subject_001"),
  branch_name: "teacher/anil-kumar/updates",
  commit_sha: "a7f3b2c8d9e1f2g3",
  commit_message: "Add real-world examples to quadratic equations",
  author_id: ObjectId("teacher_anil_id"),
  timestamp: ISODate("2024-03-20T12:00:00Z"),
  parent_commit_ids: [ObjectId("commit_126")],  // Git history
  changes: [
    {
      note_slug: "algebra/quadratic-equations",
      action: "modified",
      content_snapshot: "# Quadratic Equations\n\n...(full content)...",
      diff: { /* line-by-line changes */ }
    }
  ],
  pull_request_id: ObjectId("pr_127")
}
```

#### Collection: `content_pull_requests`
```javascript
{
  _id: ObjectId("pr_127"),
  pr_number: 127,
  title: "Add Real-World Examples to Quadratic Equations",
  source_branch: "teacher/anil-kumar/updates",
  target_branch: "main",
  source_head: ObjectId("commit_127"),
  target_head: ObjectId("commit_120"),
  base_commit: ObjectId("commit_120"),  // Common ancestor
  commits: [ObjectId("commit_127"), ObjectId("commit_126")],
  changed_files: [ /* ... */ ],
  comments: [ /* inline comments */ ],
  status: "merged",
  merged_at: ISODate("2024-03-20T14:30:00Z"),
  merge_commit_id: ObjectId("merge_commit_128")
}
```

#### Collection: `content_notes_index` (Fast Lookup)
```javascript
{
  _id: ObjectId("index_001"),
  subject_id: ObjectId("subject_001"),
  note_slug: "algebra/quadratic-equations",

  // Current state on each branch
  branches: {
    "main": {
      commit_id: ObjectId("commit_127"),
      content: "# Quadratic Equations\n\n...(published version)...",
      metadata: { version: 13, last_updated: ISODate("...") }
    },
    "teacher/anil-kumar/updates": {
      commit_id: ObjectId("commit_130"),
      content: "# Quadratic Equations\n\n...(newer draft)...",
      metadata: { version: 14, last_updated: ISODate("...") }
    }
  },

  // What students see (published)
  published: {
    branch: "main",
    commit_id: ObjectId("commit_127"),
    published_at: ISODate("2024-03-20T14:30:00Z")
  }
}
```

### Benefits of Git Architecture

#### 1. Complete Version Control
- Every change tracked with author, timestamp, commit message
- Can view or restore any previous version instantly
- Full audit trail for compliance and accountability

#### 2. Safe Parallel Development
- Teachers work on separate branches
- No risk of breaking published content
- Multiple teachers can work simultaneously on different notes

#### 3. Quality Control via Pull Requests
- Content Admin reviews all changes before students see them
- Inline comments enable specific feedback
- Teacher can revise based on feedback
- Approved changes merge atomically

#### 4. Merge Conflict Detection
- System detects when two teachers edit same content
- Content Admin can manually resolve conflicts
- Prevents data loss from concurrent edits

#### 5. Instant Rollback
- Can revert to any previous commit by SHA
- No need to manually undo changes
- Restore entire subject or single note

#### 6. Performance Optimized
- `content_notes_index` provides O(1) lookup for published content
- Students see content instantly without traversing commit history
- Background jobs keep index in sync with commits

### Real-World Scenario

**Monday 10:00 AM**: Mr. Anil Kumar creates branch `teacher/anil-kumar/quadratic-updates`

**Monday 11:00 AM**: Makes changes, commits: "Add real-world examples" (commit `abc123`)

**Monday 2:00 PM**: Creates Pull Request #127 targeting `main`

**Monday 3:00 PM**: Dr. Sharma (Content Admin) reviews PR, adds inline comment on line 49

**Monday 3:30 PM**: Mr. Anil Kumar sees comment, pushes new commit addressing feedback (commit `def456`)

**Monday 4:00 PM**: Dr. Sharma reviews new commit, approves PR

**Monday 4:01 PM**: System merges PR, creates merge commit with 2 parents

**Monday 4:01 PM**: All 142 students instantly see updated Quadratic Equations content

**Tuesday**: Another teacher can view history, see both commits, understand what changed and why

---

## Success Criteria

### Phase 1 Success (MVP Launch - Core 4 Personas)
- [ ] All 4 personas (Student, Teacher, Parent, Admin) can log in and access dashboards
- [ ] Teachers can create and unlock notes (basic content management)
- [ ] Students can view notes, highlight, and complete tasks
- [ ] Parents receive missed task notifications
- [ ] Admin can view system-wide metrics
- [ ] Weekly reports generate and send successfully

### Phase 2 Success (Office Staff & Enrollment)
- [ ] Office Staff persona implemented with onboarding workflows
- [ ] Student self-registration system functional
- [ ] Teacher onboarding workflow (create account, assign subjects, upload credentials)
- [ ] Teacher-student assignment system operational
- [ ] Parent linking system functional
- [ ] Bulk import/export working for teachers and students
- [ ] 95% of students have assigned teachers for all subjects
- [ ] Enrollment reports generating accurately

### Phase 3 Success (Content Admin & Git Workflow)
- [ ] Content Admin persona with full Git-like architecture
- [ ] Pull request workflow operational (branches, commits, merges)
- [ ] Diff viewer showing side-by-side comparisons
- [ ] Inline comment threads working on PRs
- [ ] Merge operations creating proper 2-parent commits
- [ ] Version history accessible for all notes
- [ ] Rollback capability tested and working
- [ ] Subject catalog management functional
- [ ] Curriculum standards definition enabled
- [ ] Content quality metrics tracking
- [ ] Average PR review time < 48 hours
- [ ] Content approval rate > 75%

### Phase 4 Success (Full System Rollout)
- [ ] All 6 personas fully operational
- [ ] 80% of students complete >85% of tasks weekly
- [ ] 90% of teachers publish >3 notes per week (via PRs)
- [ ] 85% of parents actively check reports
- [ ] System uptime >99%
- [ ] Average student scores improve by 10% within 3 months
- [ ] 95% of content changes go through PR workflow
- [ ] 98% of students fully enrolled with teachers assigned
- [ ] Content quality score > 4.0/5.0
- [ ] Teacher satisfaction with approval process > 80%

---

**End of Story Documentation**
*This document will guide all implementation phases and serve as the single source of truth for feature requirements.*
