from django. db import models


class Post(models.Model):
  title = models.CharField(max_length=100)
  content = models. TextField()
  date_pub= models.DateField(auto_now_add=True)

  def __str__(self):
      return self.title



class Book (models. Model):
      name = models. CharField(max_length=55)
      author = models. CharField(max_length=55)
      obloika = models.ImageField()
      year = models. IntegerField()
      price = models.CharField(max_length=55)

      def __str__(self):
          return self.name