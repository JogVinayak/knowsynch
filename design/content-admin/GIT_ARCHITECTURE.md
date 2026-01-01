# Git-Like Content Management Architecture

## Overview
This document describes a **true Git-inspired architecture** for managing educational content in MongoDB, supporting branches, commits, merges, and full version control.

---

## Core Git Concepts Mapped to MongoDB

### Traditional Git vs. KnowSynch Content Git

| Git Concept | KnowSynch Equivalent | Purpose |
|-------------|---------------------|---------|
| Repository | Subject | Container for all notes in a subject |
| Branch | Content Branch | Parallel versions (main, teacher drafts) |
| Commit | Content Commit | Snapshot of changes with metadata |
| Tree | Note Hierarchy | Structure of notes in a subject |
| Blob | Note Content | Actual markdown content |
| Merge | PR Merge | Combining teacher changes into main |
| HEAD | Current Version | Pointer to latest commit on branch |
| Tag | Release/Version | Marking significant content versions |

---

## MongoDB Collections Architecture

### 1. Collection: `subjects` (Repositories)

Each subject is a repository containing all its content.

```javascript
{
  _id: ObjectId("subject_001"),
  name: "Mathematics",
  slug: "mathematics",
  description: "Core mathematics curriculum",

  // Git-like references
  default_branch: "main",
  branches: ["main", "teacher/anil-kumar/quadratic-updates", "staging"],

  // Repository metadata
  created_by: ObjectId("content_admin_id"),
  created_at: ISODate("2024-01-01T00:00:00Z"),

  // Settings
  settings: {
    require_pr_approval: true,
    auto_merge_enabled: false,
    protected_branches: ["main", "production"]
  }
}
```

---

### 2. Collection: `content_branches`

Git branches for parallel development.

```javascript
{
  _id: ObjectId("branch_001"),
  subject_id: ObjectId("subject_001"),
  branch_name: "main",  // or "teacher/anil-kumar/quadratic-updates"

  // HEAD pointer - points to latest commit on this branch
  head_commit_id: ObjectId("commit_127"),

  // Branch metadata
  created_from: "main",  // Parent branch
  created_by: ObjectId("teacher_id"),
  created_at: ISODate("2024-03-20T10:00:00Z"),

  // Branch status
  status: "active",  // active, merged, abandoned, protected
  is_protected: false,  // main branch would be true

  // Track what notes exist on this branch
  note_tree: {
    "algebra/quadratic-equations": ObjectId("commit_127"),
    "algebra/linear-equations": ObjectId("commit_98"),
    "geometry/triangles": ObjectId("commit_45")
  }
}
```

**Key Insight**: Each branch maintains a `note_tree` mapping note slugs to their latest commit on that branch.

---

### 3. Collection: `content_commits`

Immutable snapshots of content changes (like git commits).

```javascript
{
  _id: ObjectId("commit_127"),
  subject_id: ObjectId("subject_001"),
  branch_name: "teacher/anil-kumar/quadratic-updates",

  // Commit metadata (git commit -m)
  commit_sha: "a7f3b2c8d9e1f2g3",  // Generated hash
  commit_message: "Add real-world examples to quadratic equations",
  author_id: ObjectId("teacher_id"),
  committer_id: ObjectId("teacher_id"),  // Could be different if cherry-picked
  timestamp: ISODate("2024-03-20T12:00:00Z"),

  // Parent commit (git history)
  parent_commit_ids: [ObjectId("commit_126")],  // Array for merge commits

  // Changes in this commit (git diff)
  changes: [
    {
      note_slug: "algebra/quadratic-equations",
      action: "modified",  // created, modified, deleted, renamed

      // Store actual content at this commit (blob)
      content_snapshot: "# Quadratic Equations\n\n## Introduction...\n\n## Real-World Examples...",

      // Diff from parent
      diff: {
        additions: 62,
        deletions: 8,
        hunks: [
          {
            old_start: 42,
            old_lines: 3,
            new_start: 42,
            new_lines: 15,
            changes: [
              { type: "remove", line: 44, content: "Quadratic equations are used in many fields..." },
              { type: "add", line: 44, content: "Quadratic equations appear everywhere in real life!" },
              { type: "add", line: 45, content: "" },
              { type: "add", line: 46, content: "### Example 1: Projectile Motion 🏀" }
            ]
          }
        ]
      },

      // Metadata for this note version
      metadata: {
        title: "Quadratic Equations",
        grade_level: "10",
        tags: ["algebra", "equations", "quadratic"]
      }
    }
  ],

  // Commit stats
  stats: {
    files_changed: 1,
    insertions: 62,
    deletions: 8
  },

  // PR reference (if this commit is part of a PR)
  pull_request_id: ObjectId("pr_127"),

  // Verification (content review)
  verified: false,
  verified_by: null,
  verified_at: null
}
```

**Key Insight**: Each commit stores the **full content snapshot** at that point in time, making it easy to retrieve any historical version.

---

### 4. Collection: `content_pull_requests`

Pull requests for merging branches (like GitHub PRs).

```javascript
{
  _id: ObjectId("pr_127"),
  pr_number: 127,  // Auto-incrementing human-readable number

  // Git-style PR metadata
  title: "Add Real-World Examples to Quadratic Equations",
  description: "Students have been asking for more practical applications...",

  // Branch information (git merge source target)
  source_branch: "teacher/anil-kumar/quadratic-updates",
  target_branch: "main",
  subject_id: ObjectId("subject_001"),

  // HEAD commits at time of PR creation
  source_head: ObjectId("commit_127"),
  target_head: ObjectId("commit_120"),
  base_commit: ObjectId("commit_120"),  // Common ancestor for 3-way merge

  // PR status
  status: "open",  // draft, open, approved, changes_requested, rejected, merged, closed
  merge_commit_id: null,  // Set when merged
  merged_at: null,

  // Participants
  author_id: ObjectId("teacher_id"),
  assignees: [ObjectId("content_admin_id")],
  reviewers: [
    {
      reviewer_id: ObjectId("content_admin_id"),
      status: "pending",  // pending, approved, changes_requested, commented
      reviewed_at: null
    }
  ],

  // All commits in this PR (git log source_branch ^target_branch)
  commits: [
    ObjectId("commit_127"),
    ObjectId("commit_126")
  ],

  // Files changed across all commits
  changed_files: [
    {
      note_slug: "algebra/quadratic-equations",
      action: "modified",
      additions: 87,
      deletions: 12,

      // HEAD content on both branches for comparison
      source_content: "# Quadratic Equations\n\n...(new version)...",
      target_content: "# Quadratic Equations\n\n...(current version)...",

      // Pre-computed 3-way diff
      diff: { /* ... */ }
    },
    {
      note_slug: "algebra/quadratic-practice-problems",
      action: "created",
      additions: 25,
      deletions: 0,
      source_content: "# Practice Problems...",
      target_content: null
    }
  ],

  // Merge conflicts (if any)
  has_conflicts: false,
  conflicts: [],  // List of conflicting note slugs

  // Review comments
  comments: [
    {
      comment_id: ObjectId("comment_001"),
      author_id: ObjectId("content_admin_id"),
      body: "Great addition! Could you add metric units explanation?",
      created_at: ISODate("2024-03-20T14:00:00Z"),

      // Inline comment position
      position: {
        note_slug: "algebra/quadratic-equations",
        commit_sha: "a7f3b2c8d9e1f2g3",
        line: 49,
        side: "right"  // left (old) or right (new)
      },

      // Thread
      resolved: false,
      replies: [
        {
          author_id: ObjectId("teacher_id"),
          body: "Good point! I'll add that in next commit.",
          created_at: ISODate("2024-03-20T14:10:00Z")
        }
      ]
    }
  ],

  // Labels and metadata
  labels: ["enhancement", "mathematics", "grade-10"],
  affected_students_count: 142,

  // Timestamps
  created_at: ISODate("2024-03-20T12:00:00Z"),
  updated_at: ISODate("2024-03-20T14:15:00Z")
}
```

---

### 5. Collection: `content_notes_index`

Fast lookup index for current state of notes across branches.

```javascript
{
  _id: ObjectId("note_index_001"),
  subject_id: ObjectId("subject_001"),
  note_slug: "algebra/quadratic-equations",

  // Current state on each branch
  branches: {
    "main": {
      commit_id: ObjectId("commit_120"),
      commit_sha: "x9y8z7w6v5u4t3s2",
      content: "# Quadratic Equations\n\n...",
      metadata: {
        title: "Quadratic Equations",
        version: 12,
        last_updated: ISODate("2024-02-15T10:00:00Z")
      }
    },
    "teacher/anil-kumar/quadratic-updates": {
      commit_id: ObjectId("commit_127"),
      commit_sha: "a7f3b2c8d9e1f2g3",
      content: "# Quadratic Equations\n\n...(with real-world examples)...",
      metadata: {
        title: "Quadratic Equations",
        version: 13,
        last_updated: ISODate("2024-03-20T12:00:00Z")
      }
    }
  },

  // Published state (what students see)
  published: {
    branch: "main",
    commit_id: ObjectId("commit_120"),
    published_at: ISODate("2024-02-15T10:30:00Z")
  },

  // Note metadata
  created_by: ObjectId("teacher_original"),
  created_at: ISODate("2024-01-15T00:00:00Z")
}
```

**Purpose**: This collection acts as a **fast lookup cache** so you don't have to traverse commit history for current content.

---

## Git Operations Mapped to MongoDB

### Operation 1: Create a New Branch (git checkout -b)

```javascript
// Teacher wants to work on updates without affecting main

// 1. Create new branch document
db.content_branches.insertOne({
  subject_id: ObjectId("subject_001"),
  branch_name: "teacher/anil-kumar/quadratic-updates",
  head_commit_id: ObjectId("commit_120"),  // Start from main's HEAD
  created_from: "main",
  created_by: ObjectId("teacher_anil_id"),
  created_at: new Date(),
  status: "active",
  is_protected: false,
  note_tree: {
    // Copy note tree from main branch
    "algebra/quadratic-equations": ObjectId("commit_120"),
    "algebra/linear-equations": ObjectId("commit_98")
  }
});

// 2. Update subject's branch list
db.subjects.updateOne(
  { _id: ObjectId("subject_001") },
  { $addToSet: { branches: "teacher/anil-kumar/quadratic-updates" } }
);
```

---

### Operation 2: Make Changes and Commit (git commit)

```javascript
// Teacher edits content and commits changes

// 1. Create new commit
const newCommit = {
  _id: new ObjectId(),
  subject_id: ObjectId("subject_001"),
  branch_name: "teacher/anil-kumar/quadratic-updates",
  commit_sha: generateSHA("teacher_anil" + timestamp + content),
  commit_message: "Add real-world examples to quadratic equations",
  author_id: ObjectId("teacher_anil_id"),
  timestamp: new Date(),
  parent_commit_ids: [ObjectId("commit_120")],  // Previous HEAD
  changes: [
    {
      note_slug: "algebra/quadratic-equations",
      action: "modified",
      content_snapshot: newContent,  // Full content
      diff: computedDiff,
      metadata: { title: "Quadratic Equations", grade_level: "10" }
    }
  ],
  stats: { files_changed: 1, insertions: 62, deletions: 8 }
};

db.content_commits.insertOne(newCommit);

// 2. Update branch HEAD pointer
db.content_branches.updateOne(
  {
    subject_id: ObjectId("subject_001"),
    branch_name: "teacher/anil-kumar/quadratic-updates"
  },
  {
    $set: {
      head_commit_id: newCommit._id,
      "note_tree.algebra/quadratic-equations": newCommit._id
    }
  }
);

// 3. Update notes index
db.content_notes_index.updateOne(
  {
    subject_id: ObjectId("subject_001"),
    note_slug: "algebra/quadratic-equations"
  },
  {
    $set: {
      "branches.teacher/anil-kumar/quadratic-updates": {
        commit_id: newCommit._id,
        commit_sha: newCommit.commit_sha,
        content: newContent,
        metadata: { version: 13, last_updated: new Date() }
      }
    }
  }
);
```

---

### Operation 3: Create Pull Request (GitHub PR)

```javascript
// Teacher creates PR to merge changes into main

const pr = {
  pr_number: 127,
  title: "Add Real-World Examples to Quadratic Equations",
  description: "...",
  source_branch: "teacher/anil-kumar/quadratic-updates",
  target_branch: "main",
  subject_id: ObjectId("subject_001"),
  source_head: ObjectId("commit_127"),  // Current HEAD of source
  target_head: ObjectId("commit_120"),  // Current HEAD of target
  base_commit: ObjectId("commit_120"),  // Common ancestor
  status: "open",
  author_id: ObjectId("teacher_anil_id"),
  commits: [ObjectId("commit_127"), ObjectId("commit_126")],
  changed_files: computeChangedFiles(),
  has_conflicts: checkForConflicts(),
  created_at: new Date()
};

db.content_pull_requests.insertOne(pr);
```

---

### Operation 4: Review and Merge PR (git merge)

```javascript
// Content Admin approves and merges PR

// 1. Create merge commit on target branch
const mergeCommit = {
  _id: new ObjectId(),
  subject_id: ObjectId("subject_001"),
  branch_name: "main",
  commit_sha: generateSHA("merge" + timestamp),
  commit_message: "Merge PR #127: Add real-world examples to quadratic equations",
  author_id: ObjectId("teacher_anil_id"),
  committer_id: ObjectId("content_admin_id"),
  timestamp: new Date(),
  parent_commit_ids: [
    ObjectId("commit_120"),  // Target branch HEAD
    ObjectId("commit_127")   // Source branch HEAD
  ],
  changes: [
    // Copy changes from source commits
  ],
  pull_request_id: ObjectId("pr_127")
};

db.content_commits.insertOne(mergeCommit);

// 2. Update main branch HEAD
db.content_branches.updateOne(
  { subject_id: ObjectId("subject_001"), branch_name: "main" },
  {
    $set: {
      head_commit_id: mergeCommit._id,
      "note_tree.algebra/quadratic-equations": mergeCommit._id
    }
  }
);

// 3. Update published content for students
db.content_notes_index.updateOne(
  {
    subject_id: ObjectId("subject_001"),
    note_slug: "algebra/quadratic-equations"
  },
  {
    $set: {
      "branches.main": {
        commit_id: mergeCommit._id,
        content: mergedContent
      },
      "published": {
        branch: "main",
        commit_id: mergeCommit._id,
        published_at: new Date()
      }
    }
  }
);

// 4. Update PR status
db.content_pull_requests.updateOne(
  { _id: ObjectId("pr_127") },
  {
    $set: {
      status: "merged",
      merge_commit_id: mergeCommit._id,
      merged_at: new Date()
    }
  }
);

// 5. Notify students of content update
notifyStudentsOfUpdate(note_slug, merged_content);
```

---

### Operation 5: View History (git log)

```javascript
// Get commit history for a note

function getCommitHistory(subject_id, note_slug, branch_name) {
  // 1. Get current HEAD commit for this note on branch
  const branch = db.content_branches.findOne({
    subject_id: subject_id,
    branch_name: branch_name
  });

  const currentCommitId = branch.note_tree[note_slug];

  // 2. Traverse parent commits recursively
  const history = [];
  let commit = db.content_commits.findOne({ _id: currentCommitId });

  while (commit) {
    history.push({
      sha: commit.commit_sha,
      message: commit.commit_message,
      author: commit.author_id,
      timestamp: commit.timestamp,
      changes: commit.changes.find(c => c.note_slug === note_slug)
    });

    // Move to parent
    if (commit.parent_commit_ids.length > 0) {
      commit = db.content_commits.findOne({
        _id: commit.parent_commit_ids[0]
      });
    } else {
      break;
    }
  }

  return history;
}
```

---

### Operation 6: Revert to Previous Version (git revert / checkout)

```javascript
// Content Admin wants to rollback a note to previous version

function revertNoteToCommit(subject_id, note_slug, target_commit_sha) {
  // 1. Find the target commit
  const targetCommit = db.content_commits.findOne({
    subject_id: subject_id,
    commit_sha: target_commit_sha
  });

  const noteChange = targetCommit.changes.find(c => c.note_slug === note_slug);
  const oldContent = noteChange.content_snapshot;

  // 2. Create new revert commit
  const revertCommit = {
    _id: new ObjectId(),
    subject_id: subject_id,
    branch_name: "main",
    commit_sha: generateSHA("revert" + timestamp),
    commit_message: `Revert "${note_slug}" to version ${target_commit_sha}`,
    author_id: ObjectId("content_admin_id"),
    timestamp: new Date(),
    parent_commit_ids: [getCurrentHeadCommit("main")],
    changes: [
      {
        note_slug: note_slug,
        action: "modified",
        content_snapshot: oldContent,  // Restore old content
        diff: computeDiff(currentContent, oldContent)
      }
    ]
  };

  db.content_commits.insertOne(revertCommit);

  // 3. Update branch and index
  updateBranchHead("main", revertCommit._id);
  updateNotesIndex(subject_id, note_slug, "main", oldContent, revertCommit._id);
}
```

---

## Benefits of Git-Like Architecture

### 1. **Complete History**
- Every change is tracked with author, timestamp, and message
- Can retrieve any historical version instantly
- Full audit trail for compliance

### 2. **Parallel Development**
- Teachers work on separate branches without conflicts
- Content Admin reviews before merging to main
- No risk of breaking published content

### 3. **Rollback Capability**
- Easy to revert to any previous version
- Can cherry-pick specific changes
- Undo mistakes without losing work

### 4. **Collaboration**
- Multiple teachers can work simultaneously
- Pull requests enable peer review
- Inline comments on specific changes

### 5. **Merge Conflict Detection**
- System detects when two teachers edit same content
- Content Admin can manually resolve conflicts
- Prevents data loss

### 6. **Performance**
- `content_notes_index` provides O(1) lookup for current content
- Students see published content instantly
- No need to traverse commit history for display

---

## Example Queries

### Get Current Published Content for Student

```javascript
db.content_notes_index.findOne({
  subject_id: ObjectId("subject_001"),
  note_slug: "algebra/quadratic-equations"
}).published.content
```

### Get All Open PRs for Content Admin

```javascript
db.content_pull_requests.find({
  status: "open",
  assignees: ObjectId("content_admin_id")
}).sort({ created_at: -1 })
```

### Get Teacher's Active Branches

```javascript
db.content_branches.find({
  created_by: ObjectId("teacher_anil_id"),
  status: "active"
})
```

### Compare Two Versions (git diff)

```javascript
const commit1 = db.content_commits.findOne({ commit_sha: "abc123" });
const commit2 = db.content_commits.findOne({ commit_sha: "def456" });

const content1 = commit1.changes.find(c => c.note_slug === "algebra/quadratic-equations").content_snapshot;
const content2 = commit2.changes.find(c => c.note_slug === "algebra/quadratic-equations").content_snapshot;

const diff = computeDiff(content1, content2);
```

---

## Storage Optimization

### Concern: Full content snapshots in every commit = large storage

**Solution: Hybrid approach**

1. **Store full snapshots every Nth commit** (e.g., every 10th commit)
2. **Store deltas** (diffs) for intermediate commits
3. **Reconstruct content** by applying deltas from nearest full snapshot

```javascript
{
  commit_id: ObjectId("commit_128"),
  changes: [
    {
      note_slug: "algebra/quadratic-equations",
      action: "modified",

      // Only store diff, not full content
      is_delta: true,
      delta_from: ObjectId("commit_120"),  // Last full snapshot
      delta: {
        insertions: [{ line: 46, content: "..." }],
        deletions: [{ line: 44 }]
      }
    }
  ]
}
```

---

## Conclusion

This Git-like architecture provides:
- ✅ Full version control with branches and commits
- ✅ Pull request workflow for content review
- ✅ Complete audit trail and history
- ✅ Parallel development without conflicts
- ✅ Easy rollback and recovery
- ✅ Fast lookups for published content
- ✅ Scalable with storage optimization

**This is enterprise-grade content management that scales!**
