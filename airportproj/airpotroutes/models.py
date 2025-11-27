from django.db import models

class Airport(models.Model):
    code = models.CharField(max_length=3, unique=True, primary_key=True)
    name = models.CharField(max_length=100, blank=True, null=True)  # Make nullable first
    
    def __str__(self):
        return f"{self.code} - {self.name}" if self.name else self.code

class Route(models.Model):
    POSITION_CHOICES = [
        ('left', 'Left'),
        ('right', 'Right'),
    ]
    
    airport = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name='routes')
    position = models.CharField(max_length=10, choices=POSITION_CHOICES)
    duration = models.IntegerField(help_text="Duration in minutes")
    distance = models.IntegerField(help_text="Distance in km", default=0)
    
    class Meta:
        ordering = ['position', 'duration']
    
    def __str__(self):
        return f"{self.airport.code} - {self.position} - {self.duration}min"