from django.db.models import TextField, IntegerField, CharField, Model, ForeignKey, CASCADE, DateTimeField
from django.db.models.enums import TextChoices


class Project(Model):
    name = CharField(max_length=255)
    description = TextField()
    create_ad = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)


class Task(Model):
    class TaskStatus(TextChoices):
        TODO = "todo" , "Todo"
        IN_PROGRESS = "in_progress" , "In_progress"
        DONE = "done" , "Done"

    project_id = ForeignKey("apps.Project",on_delete=CASCADE,null=True,blank=True,related_name="task")
    title = CharField(max_length=255)
    description = TextField()
    priority = IntegerField()
    due_date = DateTimeField(null=True,blank=True)
    create_ad = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
    status = CharField(max_length=255,choices=TaskStatus,default=TaskStatus.TODO)




