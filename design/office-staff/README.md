# Office Staff Persona Designs

## Overview
Office staff-focused interface designs for teacher and student onboarding, enrollment management, and administrative coordination.

## Completed Designs
- ✅ **dashboard.html** - Office staff overview and daily tasks
  - Key metrics (Active Teachers, Total Students, Fully Enrolled Students, Pending Enrollments, Teachers Pending Subjects, Missing Parent Links)
  - Today's tasks list with checkboxes and priority indicators (includes both teacher and student tasks)
  - Quick actions grid (Onboard Teacher, Onboard Student, Assign Subjects, Enroll Students, Link Parent, Bulk Import)
  - Recent activity feed showing completed onboarding actions for both teachers and students
  - Pending items with deadlines and alerts
  - Navigation organized by Teacher Onboarding, Student Onboarding, and Bulk Operations
  - Personalized greeting and task summary

## Planned Designs

### Teacher Management
- [ ] onboard-teacher.html - New teacher registration and setup
- [ ] assign-subjects-to-teacher.html - Assign subjects to teachers
- [ ] teacher-records.html - View and update teacher information

### Student Management
- [ ] review-enrollments.html - Review student self-registration and subject selections
- [ ] assign-teachers.html - Assign teachers to student-subject enrollment requests
- [ ] manage-enrollments.html - View and modify student-subject-teacher assignments
- [ ] parent-linking.html - Link parents to students
- [ ] transfer-student.html - Handle student transfers
- [ ] student-records.html - View and update student information
- [ ] bulk-enroll.html - Bulk student enrollment (for academic year start)

### General
- [ ] bulk-import.html - CSV import for teachers and students

## Key Responsibilities

### Teacher Management
- **Teacher Onboarding**: Register new teachers, collect credentials
- **Subject Assignment**: Assign subjects to teachers
- **Teacher Records**: Maintain teacher profiles and documentation
- **Account Setup**: Create login credentials and permissions

### Student Management
- **Enrollment Review**: Review student self-registration and subject selections
- **Teacher Assignment**: Assign appropriate teachers to student-subject pairs
- **Parent Coordination**: Link parents to students, update contact info
- **Verification**: Validate student information and enrollment completeness
- **Mid-year Changes**: Handle transfers, withdrawals, course changes

### Data & Coordination
- **Bulk Operations**: Import/export teacher and student data
- **Teacher-Subject-Student Links**: Ensure all relationships are properly assigned
- **Verification**: Validate all enrollments and assignments
- **Reporting**: Generate onboarding and enrollment reports

## Workflow Examples

### New Teacher Onboarding
1. Office Staff creates teacher account with credentials
2. Office Staff assigns subjects to teacher (e.g., Mathematics, Algebra)
3. Office Staff uploads required documents (ID, certificates)
4. System sends welcome email with login credentials
5. Admin approves and activates account

### New Student Registration (Self-Service)
1. **Student** signs up on platform with basic info
2. **Student** browses available subjects and selects desired courses
3. System creates enrollment requests (student-subject pairs)
4. **Office Staff** reviews enrollment requests
5. **Office Staff** assigns appropriate teacher for each subject
6. **Office Staff** links parent(s) to student account
7. System notifies assigned teachers and parents
8. Teacher can now unlock content for student

### Start of Academic Year
1. Office Staff bulk imports teacher list with subjects
2. Office Staff bulk imports student roster
3. Office Staff enrolls all students in their courses
4. Office Staff links parents to students
5. Office Staff verifies all teacher-subject-student relationships
6. Office Staff generates confirmation reports

### Mid-year Teacher Hire
1. Office Staff receives new teacher information
2. Office Staff creates teacher account
3. Office Staff assigns subjects to teach
4. Office Staff transfers students from previous teacher (if replacing)
5. System notifies students and admin

## Key Features
- **Teacher Onboarding**: Create accounts, assign subjects, upload credentials
- **Enrollment Request Review**: Review student self-registrations and subject selections
- **Teacher Assignment**: Assign appropriate teachers to student-subject enrollment requests
- **Bulk Operations**: CSV import/export for teachers and students
- **Subject Assignment**: Assign teachers to subjects they will teach
- **Relationship Management**: Teacher-subject-student three-way links
- **Parent Linking**: Connect parent accounts to students
- **Verification Tools**: Validate all enrollments and assignments
- **Search & Filter**: Find teachers/students by name, subject, grade
- **Quick Actions**: One-click common onboarding tasks
- **Document Management**: Upload and store teacher credentials, student records

## Color Usage
- Primary Blue: Enrollment actions, navigation
- Success Green: Completed enrollments, verified records
- Warning Gold: Pending tasks, missing information
- Danger Coral: Errors, conflicts in enrollment

## Reports
- **Daily Onboarding Summary**: New teachers registered and enrollment requests processed
- **Teacher Assignment Overview**: Which teachers are assigned to which subjects
- **Pending Enrollment Requests**: Student-subject pairs awaiting teacher assignment
- **Student Enrollment Status**: Fully enrolled vs. pending teacher assignment
- **Missing Parent Links**: Students without parent connections
- **Incomplete Enrollments**: Students missing teacher assignments for selected subjects
- **Teacher Credentials**: Document verification status
- **Academic Year Readiness**: All relationships verified before term start
