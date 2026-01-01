# Content Admin Persona Designs

## Overview
Content Admin-focused interface designs for curriculum management, content quality control, subject administration, and teacher content review.

## Completed Designs
- ✅ **dashboard.html** - Content management overview
  - Key metrics (Total Subjects, Active Subjects, Pending Approvals, Notes Under Review, Content Items, Teachers Requesting Changes)
  - Pending review requests from teachers with priority
  - Quick actions grid (Add Subject, Review Notes, Approve Changes, Archive Subject, Content Analytics, Bulk Operations)
  - Subject health overview with status indicators
  - Recent content activity feed
  - Content quality alerts
  - Navigation organized by Subject Management, Content Review, and Analytics

- ✅ **review-pull-request.html** - Git-style pull request review interface
  - PR header with status badges (Open, Merged, Changes Requested, Rejected)
  - PR metadata (author, commits, time, affected students)
  - File changes summary (+87 additions, -12 deletions, 3 files changed)
  - Tabs: Conversation, Commits, Files Changed
  - Git-style diff viewer with line-by-line comparison
  - Color-coded additions (green background) and deletions (red background)
  - Line numbers for both old and new versions
  - Inline comment threads with avatar, timestamp, and reply
  - Section headers showing diff locations (@@ Section 3: Applications @@)
  - Review actions sidebar: Approve & Merge, Request Changes, Comment, Reject & Close
  - Commit history with SHA hashes and commit messages
  - Labels (enhancement, mathematics) and reviewers section
  - Modified/Added/Deleted file badges
  - Real-time collaboration with comment resolution

## Planned Designs

### Subject Management
- [ ] manage-subjects.html - Add, edit, archive subjects
- [ ] subject-details.html - Deep dive into subject content and structure
- [ ] subject-standards.html - Define curriculum standards per subject

### Content Review
- [ ] pull-requests-list.html - All PRs (open, merged, closed) with filters
- [ ] approve-notes.html - Batch approval workflow
- [ ] content-history.html - Full audit trail with git-style commit log

### Content Operations
- [ ] refactor-content.html - Reorganize and restructure existing notes
- [ ] content-analytics.html - Usage stats, effectiveness metrics
- [ ] quality-reports.html - Content quality and consistency reports

## Database Structure (One Page = One Document)

### Content Documents Collection: `notes`
Each note/concept/lesson page is a **single MongoDB document**:

```javascript
{
  _id: ObjectId("..."),
  subject_id: ObjectId("..."),
  title: "Quadratic Equations",
  slug: "mathematics/algebra/quadratic-equations",
  content: "# Quadratic Equations\n\n## Introduction...",  // Markdown content
  version: 5,  // Current version number
  created_by: ObjectId("teacher_id"),
  created_at: ISODate("2024-01-15T10:00:00Z"),
  updated_at: ISODate("2024-03-20T14:30:00Z"),
  status: "published",  // draft, pending_review, published, archived
  metadata: {
    grade_level: "10",
    difficulty: "intermediate",
    estimated_time: 45,  // minutes
    prerequisites: [ObjectId("note_id_1"), ObjectId("note_id_2")],
    tags: ["algebra", "equations", "quadratic"]
  },
  stats: {
    views: 1247,
    avg_time_spent: 28,  // minutes
    student_highlights: 342,
    completion_rate: 0.87
  }
}
```

### Pull Requests Collection: `content_pull_requests`
Git-style change requests from teachers:

```javascript
{
  _id: ObjectId("..."),
  pr_number: 127,
  title: "Add Real-World Examples to Quadratic Equations",
  description: "Students have been asking for more practical applications...",
  author_id: ObjectId("teacher_id"),
  reviewer_id: ObjectId("content_admin_id"),
  status: "open",  // draft, open, approved, changes_requested, rejected, merged
  created_at: ISODate("2024-03-20T12:00:00Z"),
  updated_at: ISODate("2024-03-20T14:15:00Z"),
  merged_at: null,

  // Files changed in this PR
  changed_files: [
    {
      note_id: ObjectId("..."),
      file_path: "mathematics/algebra/quadratic-equations.md",
      action: "modified",  // modified, added, deleted
      additions: 62,
      deletions: 8,
      old_content: "...",  // Original content (for diff)
      new_content: "...",  // Proposed content
      diff: {
        sections: [
          {
            old_start: 42,
            new_start: 42,
            changes: [
              { type: "remove", line_num: 44, content: "..." },
              { type: "add", line_num: 44, content: "..." }
            ]
          }
        ]
      }
    }
  ],

  // Commits in this PR
  commits: [
    {
      sha: "a7f3b2c",
      message: "Add real-world examples section to quadratic equations",
      author_id: ObjectId("teacher_id"),
      timestamp: ISODate("2024-03-20T12:00:00Z"),
      changes: { additions: 45, deletions: 5 }
    },
    {
      sha: "d4e9f1a",
      message: "Add practice problems for real-world applications",
      author_id: ObjectId("teacher_id"),
      timestamp: ISODate("2024-03-20T13:00:00Z"),
      changes: { additions: 25, deletions: 0 }
    }
  ],

  // Review comments
  comments: [
    {
      comment_id: ObjectId("..."),
      author_id: ObjectId("content_admin_id"),
      body: "Great addition! Could you add the metric units explanation?",
      created_at: ISODate("2024-03-20T14:00:00Z"),
      line_reference: { file_path: "...", line_num: 49 },  // Inline comment
      resolved: false,
      replies: [
        {
          author_id: ObjectId("teacher_id"),
          body: "Good point! I'll add a note explaining that...",
          created_at: ISODate("2024-03-20T14:10:00Z")
        }
      ]
    }
  ],

  // PR metadata
  labels: ["enhancement", "mathematics"],
  affected_students_count: 142,
  merge_conflicts: false
}
```

### Content Version History Collection: `content_versions`
Full audit trail (like git log):

```javascript
{
  _id: ObjectId("..."),
  note_id: ObjectId("..."),
  version: 5,
  pr_id: ObjectId("..."),  // Reference to the PR that created this version
  commit_sha: "a7f3b2c",
  content_snapshot: "...",  // Full content at this version
  diff_from_previous: {
    additions: 62,
    deletions: 8,
    changes: [...]
  },
  created_by: ObjectId("teacher_id"),
  approved_by: ObjectId("content_admin_id"),
  created_at: ISODate("2024-03-20T14:30:00Z"),
  commit_message: "Add real-world examples to quadratic equations"
}
```

### Key Design Principles:

1. **Git-Like Architecture**: Full version control with branches, commits, and merges ([See GIT_ARCHITECTURE.md](GIT_ARCHITECTURE.md))
2. **One Page = One Commit**: Each note version is stored as an immutable commit
3. **Branch-Based Development**: Teachers work on separate branches, merge via PRs
4. **Immutable History**: Every commit is preserved with full content snapshot
5. **Atomic Operations**: Merging a PR creates merge commit atomically
6. **No File System**: All content lives in MongoDB, file paths are logical slugs
7. **Fast Lookups**: `content_notes_index` provides O(1) access to published content

**📖 For complete Git-like architecture details, see [GIT_ARCHITECTURE.md](GIT_ARCHITECTURE.md)**

## Key Responsibilities

### Subject & Curriculum Management
- **Add New Subjects**: Create and configure new subjects in the system
- **Subject Standards**: Define learning objectives and curriculum standards
- **Subject Archival**: Archive outdated or discontinued subjects
- **Cross-Subject Coordination**: Ensure consistency across related subjects

### Content Quality Control
- **Review Change Requests**: Approve or reject teacher-submitted content modifications
- **Note Refactoring**: Reorganize and improve existing content structure
- **Quality Assurance**: Ensure content meets educational standards
- **Consistency Checks**: Maintain uniform formatting and terminology

### Teacher Collaboration
- **Receive Notifications**: Get alerts when teachers request content changes
- **Provide Feedback**: Communicate revision requirements to teachers
- **Version Control**: Track content changes and maintain history
- **Approval Workflow**: Multi-step review for significant changes

### Analytics & Reporting
- **Content Effectiveness**: Track which content performs best
- **Usage Analytics**: Monitor content engagement across subjects
- **Quality Metrics**: Identify content needing improvement
- **Subject Performance**: Compare effectiveness across subjects

## Workflow Examples

### Teacher Requests Content Change (Git-Style Pull Request)
1. **Teacher** identifies issue in existing note or wants to add content
2. **Teacher** creates a "Content Pull Request" with:
   - Title and description of changes
   - Diff view showing additions/deletions (like Git diff)
   - Reason for change
   - Affected students/classes
3. System creates PR notification for **Content Admin**
4. **Content Admin** reviews PR with Git-style interface:
   - **Files Changed**: List of notes modified/added/deleted
   - **Diff View**: Side-by-side or unified diff
   - **Comments**: Inline comments on specific lines
   - **Commits**: If multiple edits, show as separate commits
5. **Content Admin** can:
   - **Approve & Merge**: Changes go live immediately
   - **Request Changes**: Add review comments, send back to teacher
   - **Comment**: Ask questions without blocking approval
   - **Reject & Close**: Decline with explanation
6. **Teacher** can respond to comments and push new commits
7. System tracks full history with commit log
8. If approved, changes are merged and students see updated content

### Adding New Subject
1. **Content Admin** creates new subject (e.g., "Data Science")
2. **Content Admin** defines curriculum standards and learning objectives
3. **Content Admin** sets subject metadata (grade levels, prerequisites)
4. System makes subject available in subject catalog
5. **Office Staff** can now assign teachers to this subject
6. **Students** can now enroll in this subject
7. **Teachers** can start creating content for this subject

### Periodic Content Refactoring
1. **Content Admin** reviews subject content analytics
2. **Content Admin** identifies notes with low engagement or outdated info
3. **Content Admin** creates refactoring plan
4. **Content Admin** can:
   - Edit notes directly for minor fixes
   - Request teacher to revise content
   - Merge duplicate content
   - Reorganize note hierarchy
5. **Content Admin** publishes refactored content
6. System notifies affected teachers and students

### Content Quality Audit
1. **Content Admin** runs quality report (monthly)
2. System identifies:
   - Notes with no student engagement
   - Subjects with incomplete curriculum coverage
   - Content flagged by students/teachers
   - Inconsistent formatting
3. **Content Admin** prioritizes issues
4. **Content Admin** assigns fixes to appropriate teachers or handles directly
5. **Content Admin** tracks resolution

## Key Features

### Git-Style Content Management
- **Pull Request Workflow**: Teachers submit PRs for all content changes
- **Diff Viewer**: Side-by-side or unified diff view (like GitHub)
- **Inline Comments**: Comment on specific lines of content
- **Commit History**: Track all changes with full audit trail
- **Merge Conflicts**: Detect if multiple teachers edit same content
- **Branch Preview**: Preview changes before merging
- **One Page = One DB Entry**: Each note/concept is a single document

### Review & Approval
- **PR Dashboard**: List all open, merged, closed pull requests
- **Review Status**: Draft, Pending Review, Approved, Changes Requested, Rejected
- **Multi-commit PRs**: Teachers can make multiple edits before submitting
- **File Tree**: See all changed files in a PR
- **Approval Actions**: Approve & Merge, Request Changes, Comment, Reject & Close

### Content Organization
- **Subject Catalog Management**: Add, edit, archive subjects
- **Note Refactoring Tools**: Reorganize and improve content structure
- **Quality Dashboards**: Analytics on content effectiveness
- **Bulk Operations**: Mass updates, imports, exports
- **Curriculum Standards**: Define learning objectives per subject
- **Content Search**: Find and filter notes across all subjects

## Permissions & Access
Content Admin has elevated privileges:
- **Read**: All content across all subjects (even unpublished)
- **Write**: Can edit any note directly (with audit trail)
- **Approve**: Can approve teacher change requests
- **Create**: Can create new subjects and curriculum standards
- **Archive**: Can archive subjects and content
- **Analytics**: Full access to content performance data

**Cannot**:
- Manage user accounts (Admin responsibility)
- Enroll students or assign teachers (Office Staff responsibility)
- View student grades or personal data (privacy protection)

## Color Usage
- Primary Blue: Subject actions, navigation
- Success Green: Approved changes, high-quality content
- Warning Gold: Pending reviews, content needing attention
- Danger Coral: Rejected changes, quality issues
- Purple: Analytics and reports

## Notifications
Content Admin receives notifications for:
- New teacher change requests
- Content flagged by teachers/students
- Low-performing content alerts
- Subject standards updates needed
- Scheduled content review reminders

## Reports
- **Weekly Content Review Summary**: Pending requests, approvals, rejections
- **Monthly Subject Health Report**: Content coverage, engagement, quality scores
- **Content Effectiveness Report**: Which notes/subjects perform best
- **Teacher Contribution Report**: Content created/modified by each teacher
- **Quality Audit Report**: Content issues and resolutions
- **Subject Comparison Report**: Cross-subject analytics

## Integration Points

### With Teachers
- Teachers submit change requests → Content Admin reviews
- Content Admin requests revisions → Teachers receive tasks
- Content Admin approves changes → Teachers notified

### With Students
- Content Admin publishes/updates notes → Students see changes
- Students flag content issues → Content Admin investigates

### With Office Staff
- Content Admin creates subject → Office Staff can assign it
- Office Staff reports curriculum gaps → Content Admin addresses

### With Admin
- Content Admin reports on system-wide content health
- Admin monitors Content Admin activity and approvals

## Metrics to Track

### Content Quality KPIs
- Pending change requests (target: < 10)
- Average review time (target: < 48 hours)
- Content approval rate (indicates teacher-admin alignment)
- Notes with recent updates (indicates active maintenance)
- Student engagement per note (views, time spent, highlights)

### Subject Health KPIs
- Active subjects count
- Subjects with complete curriculum coverage
- Subjects with no activity (candidates for archival)
- Average content quality score per subject

### System Impact KPIs
- Total content items in system
- Content growth rate (new notes per week)
- Content refactoring rate (improved notes per month)
- Teacher satisfaction with approval process
