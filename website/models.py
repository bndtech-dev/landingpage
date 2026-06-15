from django.core.validators import RegexValidator
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SiteSetting(TimeStampedModel):
    site_name = models.CharField(max_length=120, default='GrowLeaf Digital')
    brand_short_name = models.CharField(max_length=60, default='GrowLeaf')
    logo = models.FileField(
        upload_to='logos/',
        blank=True,
        help_text='Upload logo untuk navbar. Rekomendasi PNG/SVG/WebP transparan.',
    )
    tagline = models.CharField(max_length=180)
    description = models.TextField()
    meta_title = models.CharField(
        max_length=180,
        default='GrowLeaf Digital - Landing Page Modern untuk Bisnis Hijau',
    )
    meta_description = models.TextField(
        default='Landing page modern, responsive, dan SEO friendly untuk membantu bisnis meningkatkan kepercayaan, konversi, dan pertumbuhan online.',
    )
    meta_keywords = models.CharField(
        max_length=255,
        default='landing page modern, landing page responsive, SEO friendly, desain hijau, digital marketing',
    )
    og_title = models.CharField(
        max_length=180,
        default='GrowLeaf Digital - Tumbuhkan Bisnis Lebih Cepat',
    )
    og_description = models.TextField(
        default='Solusi landing page modern dengan desain hijau gradasi, cepat, responsive, dan siap SEO.',
    )
    hero_eyebrow = models.CharField(
        max_length=120,
        default='Landing page modern dan siap konversi',
    )
    hero_title = models.CharField(
        max_length=220,
        default='Tumbuhkan bisnis Anda dengan halaman yang cepat, elegan, dan SEO friendly.',
    )
    hero_description = models.TextField(
        default='GrowLeaf membantu brand tampil profesional sejak kunjungan pertama melalui desain responsive, pesan yang jelas, dan struktur halaman yang mudah ditemukan mesin pencari.',
    )
    primary_button_text = models.CharField(max_length=60, default='Mulai Sekarang')
    primary_button_url = models.CharField(max_length=200, default='#kontak')
    secondary_button_text = models.CharField(max_length=60, default='Lihat Fitur')
    secondary_button_url = models.CharField(max_length=200, default='#fitur')
    dashboard_percentage = models.CharField(max_length=20, default='+37%')
    feature_eyebrow = models.CharField(max_length=80, default='Fitur utama')
    feature_title = models.CharField(
        max_length=180,
        default='Dibangun untuk membuat pengunjung yakin lebih cepat.',
    )
    solution_eyebrow = models.CharField(max_length=80, default='Solusi bisnis')
    solution_title = models.CharField(
        max_length=180,
        default='Satu halaman yang terasa premium, fokus, dan mudah dipercaya.',
    )
    solution_description = models.TextField(
        default='Gunakan landing page ini untuk produk digital, layanan profesional, kampanye promosi, atau profil bisnis yang perlu tampil kuat di pencarian dan perangkat mobile.',
    )
    testimonial_eyebrow = models.CharField(max_length=80, default='Testimoni')
    testimonial_title = models.CharField(
        max_length=180,
        default='Dipercaya untuk membuat brand terlihat lebih matang.',
    )
    faq_eyebrow = models.CharField(max_length=80, default='FAQ')
    faq_title = models.CharField(max_length=180, default='Pertanyaan yang sering muncul.')
    cta_eyebrow = models.CharField(max_length=80, default='Siap bertumbuh?')
    cta_title = models.CharField(
        max_length=180,
        default='Buat impresi pertama yang lebih kuat hari ini.',
    )
    cta_button_text = models.CharField(max_length=60, default='Hubungi Kami')
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    address = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Site Setting'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.site_name


class HeroStat(TimeStampedModel):
    value = models.CharField(max_length=40)
    label = models.CharField(max_length=80)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'label']

    def __str__(self):
        return f'{self.value} {self.label}'


class TrustBadge(TimeStampedModel):
    label = models.CharField(max_length=80)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'label']

    def __str__(self):
        return self.label


class Feature(TimeStampedModel):
    title = models.CharField(max_length=120)
    description = models.TextField()
    icon_label = models.CharField(max_length=12, default='01')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class SolutionItem(TimeStampedModel):
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.description[:80]


class Testimonial(TimeStampedModel):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    company = models.CharField(max_length=120, blank=True)
    quote = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class FAQ(TimeStampedModel):
    question = models.CharField(max_length=180)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'
        ordering = ['order', 'question']

    def __str__(self):
        return self.question


class ContactMessage(TimeStampedModel):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=160)
    message = models.TextField()
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'


class MetaPixel(TimeStampedModel):
    name = models.CharField(max_length=120, default='Meta Pixel')
    pixel_id = models.CharField(
        max_length=40,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d+$',
                message='Meta Pixel ID hanya boleh berisi angka.',
            )
        ],
        help_text='Isi hanya Pixel ID, contoh: 123456789012345.',
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Meta Pixel'
        verbose_name_plural = 'Meta Pixels'

    def __str__(self):
        return f'{self.name} ({self.pixel_id})'
