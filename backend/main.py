from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from typing import List
import database
import models
import schemas

app = FastAPI(title="CRUD Application API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
database.init_db()


# Milestone endpoints
@app.get("/api/milestones", response_model=List[schemas.Milestone])
def get_milestones(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    milestones = db.query(models.Milestone).offset(skip).limit(limit).all()
    return milestones


@app.get("/api/milestones/{milestone_id}", response_model=schemas.Milestone)
def get_milestone(milestone_id: int, db: Session = Depends(database.get_db)):
    milestone = db.query(models.Milestone).filter(models.Milestone.id == milestone_id).first()
    if not milestone:
        raise HTTPException(status_code=404, detail="Milestone not found")
    return milestone


@app.post("/api/milestones", response_model=schemas.Milestone)
def create_milestone(milestone: schemas.MilestoneCreate, db: Session = Depends(database.get_db)):
    db_milestone = models.Milestone(**milestone.dict())
    db.add(db_milestone)
    db.commit()
    db.refresh(db_milestone)
    return db_milestone


@app.put("/api/milestones/{milestone_id}", response_model=schemas.Milestone)
def update_milestone(milestone_id: int, milestone: schemas.MilestoneUpdate, db: Session = Depends(database.get_db)):
    db_milestone = db.query(models.Milestone).filter(models.Milestone.id == milestone_id).first()
    if not db_milestone:
        raise HTTPException(status_code=404, detail="Milestone not found")
    
    update_data = milestone.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_milestone, field, value)
    
    db.commit()
    db.refresh(db_milestone)
    return db_milestone


@app.delete("/api/milestones/{milestone_id}")
def delete_milestone(milestone_id: int, db: Session = Depends(database.get_db)):
    db_milestone = db.query(models.Milestone).filter(models.Milestone.id == milestone_id).first()
    if not db_milestone:
        raise HTTPException(status_code=404, detail="Milestone not found")
    db.delete(db_milestone)
    db.commit()
    return {"message": "Milestone deleted successfully"}


# Label endpoints
@app.get("/api/labels", response_model=List[schemas.Label])
def get_labels(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    labels = db.query(models.Label).offset(skip).limit(limit).all()
    return labels


@app.get("/api/labels/{label_id}", response_model=schemas.Label)
def get_label(label_id: int, db: Session = Depends(database.get_db)):
    label = db.query(models.Label).filter(models.Label.id == label_id).first()
    if not label:
        raise HTTPException(status_code=404, detail="Label not found")
    return label


@app.post("/api/labels", response_model=schemas.Label)
def create_label(label: schemas.LabelCreate, db: Session = Depends(database.get_db)):
    db_label = models.Label(**label.dict())
    db.add(db_label)
    db.commit()
    db.refresh(db_label)
    return db_label


@app.put("/api/labels/{label_id}", response_model=schemas.Label)
def update_label(label_id: int, label: schemas.LabelUpdate, db: Session = Depends(database.get_db)):
    db_label = db.query(models.Label).filter(models.Label.id == label_id).first()
    if not db_label:
        raise HTTPException(status_code=404, detail="Label not found")
    
    update_data = label.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_label, field, value)
    
    db.commit()
    db.refresh(db_label)
    return db_label


@app.delete("/api/labels/{label_id}")
def delete_label(label_id: int, db: Session = Depends(database.get_db)):
    db_label = db.query(models.Label).filter(models.Label.id == label_id).first()
    if not db_label:
        raise HTTPException(status_code=404, detail="Label not found")
    db.delete(db_label)
    db.commit()
    return {"message": "Label deleted successfully"}


# Author endpoints
@app.get("/api/authors", response_model=List[schemas.Author])
def get_authors(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    authors = db.query(models.Author).offset(skip).limit(limit).all()
    return authors


@app.get("/api/authors/{author_id}", response_model=schemas.Author)
def get_author(author_id: int, db: Session = Depends(database.get_db)):
    author = db.query(models.Author).filter(models.Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author


@app.post("/api/authors", response_model=schemas.Author)
def create_author(author: schemas.AuthorCreate, db: Session = Depends(database.get_db)):
    db_author = models.Author(**author.dict())
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author


@app.put("/api/authors/{author_id}", response_model=schemas.Author)
def update_author(author_id: int, author: schemas.AuthorUpdate, db: Session = Depends(database.get_db)):
    db_author = db.query(models.Author).filter(models.Author.id == author_id).first()
    if not db_author:
        raise HTTPException(status_code=404, detail="Author not found")
    
    update_data = author.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_author, field, value)
    
    db.commit()
    db.refresh(db_author)
    return db_author


@app.delete("/api/authors/{author_id}")
def delete_author(author_id: int, db: Session = Depends(database.get_db)):
    db_author = db.query(models.Author).filter(models.Author.id == author_id).first()
    if not db_author:
        raise HTTPException(status_code=404, detail="Author not found")
    db.delete(db_author)
    db.commit()
    return {"message": "Author deleted successfully"}


# Assignee endpoints
@app.get("/api/assignees", response_model=List[schemas.Assignee])
def get_assignees(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    assignees = db.query(models.Assignee).offset(skip).limit(limit).all()
    return assignees


@app.get("/api/assignees/{assignee_id}", response_model=schemas.Assignee)
def get_assignee(assignee_id: int, db: Session = Depends(database.get_db)):
    assignee = db.query(models.Assignee).filter(models.Assignee.id == assignee_id).first()
    if not assignee:
        raise HTTPException(status_code=404, detail="Assignee not found")
    return assignee


@app.post("/api/assignees", response_model=schemas.Assignee)
def create_assignee(assignee: schemas.AssigneeCreate, db: Session = Depends(database.get_db)):
    db_assignee = models.Assignee(**assignee.dict())
    db.add(db_assignee)
    db.commit()
    db.refresh(db_assignee)
    return db_assignee


@app.put("/api/assignees/{assignee_id}", response_model=schemas.Assignee)
def update_assignee(assignee_id: int, assignee: schemas.AssigneeUpdate, db: Session = Depends(database.get_db)):
    db_assignee = db.query(models.Assignee).filter(models.Assignee.id == assignee_id).first()
    if not db_assignee:
        raise HTTPException(status_code=404, detail="Assignee not found")
    
    update_data = assignee.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_assignee, field, value)
    
    db.commit()
    db.refresh(db_assignee)
    return db_assignee


@app.delete("/api/assignees/{assignee_id}")
def delete_assignee(assignee_id: int, db: Session = Depends(database.get_db)):
    db_assignee = db.query(models.Assignee).filter(models.Assignee.id == assignee_id).first()
    if not db_assignee:
        raise HTTPException(status_code=404, detail="Assignee not found")
    db.delete(db_assignee)
    db.commit()
    return {"message": "Assignee deleted successfully"}


# Issue endpoints
@app.get("/api/issues", response_model=List[schemas.Issue])
def get_issues(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    issues = db.query(models.Issue)\
        .options(joinedload(models.Issue.author),
                 joinedload(models.Issue.milestone),
                 joinedload(models.Issue.labels),
                 joinedload(models.Issue.assignees),
                 joinedload(models.Issue.sub_issues))\
        .offset(skip).limit(limit).all()
    return issues


@app.get("/api/issues/{issue_id}", response_model=schemas.Issue)
def get_issue(issue_id: int, db: Session = Depends(database.get_db)):
    issue = db.query(models.Issue)\
        .options(joinedload(models.Issue.author),
                 joinedload(models.Issue.milestone),
                 joinedload(models.Issue.labels),
                 joinedload(models.Issue.assignees),
                 joinedload(models.Issue.sub_issues))\
        .filter(models.Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue


@app.post("/api/issues", response_model=schemas.Issue)
def create_issue(issue: schemas.IssueCreate, db: Session = Depends(database.get_db)):
    issue_data = issue.dict()
    label_ids = issue_data.pop("label_ids", [])
    assignee_ids = issue_data.pop("assignee_ids", [])
    
    db_issue = models.Issue(**issue_data)
    
    # Add labels
    if label_ids:
        labels = db.query(models.Label).filter(models.Label.id.in_(label_ids)).all()
        db_issue.labels = labels
    
    # Add assignees
    if assignee_ids:
        assignees = db.query(models.Assignee).filter(models.Assignee.id.in_(assignee_ids)).all()
        db_issue.assignees = assignees
    
    db.add(db_issue)
    db.commit()
    db.refresh(db_issue)
    return db_issue


@app.put("/api/issues/{issue_id}", response_model=schemas.Issue)
def update_issue(issue_id: int, issue: schemas.IssueUpdate, db: Session = Depends(database.get_db)):
    db_issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not db_issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    
    update_data = issue.dict(exclude_unset=True)
    label_ids = update_data.pop("label_ids", None)
    assignee_ids = update_data.pop("assignee_ids", None)
    
    for field, value in update_data.items():
        setattr(db_issue, field, value)
    
    # Update labels
    if label_ids is not None:
        labels = db.query(models.Label).filter(models.Label.id.in_(label_ids)).all()
        db_issue.labels = labels
    
    # Update assignees
    if assignee_ids is not None:
        assignees = db.query(models.Assignee).filter(models.Assignee.id.in_(assignee_ids)).all()
        db_issue.assignees = assignees
    
    db.commit()
    db.refresh(db_issue)
    return db_issue


@app.delete("/api/issues/{issue_id}")
def delete_issue(issue_id: int, db: Session = Depends(database.get_db)):
    db_issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not db_issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    db.delete(db_issue)
    db.commit()
    return {"message": "Issue deleted successfully"}


@app.get("/api/issues/{issue_id}/sub-issues", response_model=List[schemas.Issue])
def get_sub_issues(issue_id: int, db: Session = Depends(database.get_db)):
    sub_issues = db.query(models.Issue).filter(models.Issue.parent_issue_id == issue_id).all()
    return sub_issues

