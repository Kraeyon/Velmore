from django.db import migrations


def add_sample_testimonials(apps, schema_editor):
    Testimonial = apps.get_model('chat', 'Testimonial')
    
    testimonials = [
        {
            'customer_name': 'Herbert Dare',
            'job_title': 'Web Designer',
            'rating': 5,
            'feedback': 'The quality of their printing is outstanding! Our team shirts look professional and the colors are vibrant. Highly recommended for any business!',
            'is_active': True,
        },
        {
            'customer_name': 'Shawna Johns',
            'job_title': 'Developer',
            'rating': 5,
            'feedback': 'Fast turnaround and excellent customer service. They helped me create custom merchandise for my event. Will definitely order again!',
            'is_active': True,
        },
        {
            'customer_name': 'Hugo Laris',
            'job_title': 'Director',
            'rating': 5,
            'feedback': 'Amazing attention to detail! The prints came out exactly as I envisioned. Their team really understands what customers need.',
            'is_active': True,
        },
        {
            'customer_name': 'Mary Louis',
            'job_title': 'Copy Writer',
            'rating': 5,
            'feedback': 'Best printing service I have ever used! The quality is top-notch and the prices are very reasonable. Velmore Arts is my go-to for all printing needs.',
            'is_active': True,
        },
    ]
    
    for data in testimonials:
        Testimonial.objects.create(**data)


def remove_sample_testimonials(apps, schema_editor):
    Testimonial = apps.get_model('chat', 'Testimonial')
    Testimonial.objects.filter(
        customer_name__in=['Herbert Dare', 'Shawna Johns', 'Hugo Laris', 'Mary Louis']
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0022_testimonial'),
    ]

    operations = [
        migrations.RunPython(add_sample_testimonials, remove_sample_testimonials),
    ]
