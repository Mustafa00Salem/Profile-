from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class SkillsRight(models.Model):
    skill_name_rigth = models.CharField(max_length = 100)
    percentage_rigth = models.PositiveIntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    def __str__(self):
        return self.skill_name_rigth

class SkillsLeft(models.Model):
    skill_name_left = models.CharField(max_length = 100)
    percentage_left = models.PositiveIntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    def __str__(self):
        return self.skill_name_left

class Experience(models.Model):
    experience_name = models.CharField(max_length=100)
    description = models.TextField(max_length=100, blank=True, null=True)
    company = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    start_year = models.CharField(max_length=20, blank=True, null=True)
    end_year = models.CharField(max_length=20, blank=True, null=True)


    def __str__(self):
        return self.experience_name

class Profile(models.Model):
        POSITION_CHOICES = [
            ('top', 'Top Section'),
            ('bottom', 'Bottom Section'),
        ]
        ICONS = [
            ("flaticon-github-logo", "GitHub"),
            ("flaticon-dribbble", "Dribbble"),
            ("flaticon-behance-logo", "Behance"),
            ("flaticon-themeforest", "ThemeForest"),
            ("flaticon-flickr-website-logo-silhouette", "Flickr"),
            ("flaticon-smug", "SmugMug"),
            ("flaticon-squarespace-logo", "SquareSpace"),
            ("flaticon-bitbucket-logotype-camera-lens-in-perspective", "BitBucket"),
        ]


        icon_class = models.CharField(max_length=100, choices=ICONS)
        url = models.URLField(blank=True, null=True)
        position = models.CharField(max_length=10, choices=POSITION_CHOICES, default='top')

        def __str__(self):
            #self.icon_class
            return f"{self.get_icon_class_display()} ({self.position})"

class Portfolio(models.Model):
#    POSITION_CHOICES = [
 #       ('top', 'Top Section'),
  #      ('bottom', 'Bottom Section'),
   #     ]
    portfolio_name = models.CharField(max_length=100 , default="My Portfolio")
    portfolio_image = models.ImageField(upload_to="portfolio_img")
    portfolio_link = models.CharField(max_length = 100, blank = True, null = True)
#   portfolio_position = models.CharField(max_length=10, choices=POSITION_CHOICES, default='top')

    def __str__(self):
        return self.portfolio_name

class Contact(models.Model):
    name = models.CharField(max_length = 100)
    email = models.EmailField()
    subject = models.CharField(max_length = 100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
