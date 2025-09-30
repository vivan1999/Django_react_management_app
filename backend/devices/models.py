from django.db import models

# Create your models here.
class Devices(models.Model):
    type_choices =["Mobile","Sensor"]
    id= models.UUIDField(unique=True,blank=False,null=False,primary_key=True)
    device_name = models.CharField(max_length=200,db_column="device_name",db_index=True)
    device_type = models.CharField(choices=type_choices)

    def __str__(self):
        return str(self.device_name)