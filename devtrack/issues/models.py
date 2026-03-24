from abc import ABC, abstractmethod
from datetime import datetime

class BaseEntity(ABC):
    @abstractmethod
    def validate(self):
        pass

    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
        }

class Reporter(BaseEntity):
    def __init__(self, id, name, email, team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team

    def validate(self):
        if not self.name:
            raise ValueError('Name cannot be empty')
        if '@' not in self.email:
            raise ValueError('Invalid email')

class Issue(BaseEntity):
    def __init__(self, id, title, description, status, priority, reporter_id, created_at=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id
        self.created_at = created_at if created_at else str(datetime.now())

    def validate(self):
        if not self.title:
            raise ValueError('Title cannot be empty')
        
        valid_statuses = ['open', 'in_progress', 'resolved', 'closed']
        if self.status not in valid_statuses:
            raise ValueError(f'Status must be one of: {", ".join(valid_statuses)}')
            
        valid_priorities = ['low', 'medium', 'high', 'critical']
        if self.priority not in valid_priorities:
            raise ValueError(f'Priority must be one of: {", ".join(valid_priorities)}')

    def describe(self):
        return f"{self.title} [{self.priority}]"

class CriticalIssue(Issue):
    def describe(self):
        return f"[URGENT] {self.title} - needs immediate attention"

class LowPriorityIssue(Issue):
    def describe(self):
        return f"{self.title} - low priority, handle when free"