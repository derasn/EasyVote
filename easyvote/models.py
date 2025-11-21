from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Position(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name}"

class Candidate(models.Model):
    first_name = models.CharField(max_length=128, null=False)
    last_name = models.CharField(max_length=128, null=False)
    department = models.CharField(max_length=255, null=False)
    position = models.ForeignKey(Position, on_delete=models.CASCADE, related_name="candidates")
    phone = models.CharField(max_length=11)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Ballot(models.Model):
    voter = models.ForeignKey(User, on_delete=models.CASCADE)
    position = models.ForeignKey(Position, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    time = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('voter', 'position')

    def __str__(self):
        return f"{self.voter.username} voted for {self.candidate.first_name} {self.candidate.last_name}"