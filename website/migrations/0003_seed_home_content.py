from django.db import migrations


def seed_home_content(apps, schema_editor):
    SiteSetting = apps.get_model('website', 'SiteSetting')
    HeroStat = apps.get_model('website', 'HeroStat')
    TrustBadge = apps.get_model('website', 'TrustBadge')
    Feature = apps.get_model('website', 'Feature')
    SolutionItem = apps.get_model('website', 'SolutionItem')
    Testimonial = apps.get_model('website', 'Testimonial')
    FAQ = apps.get_model('website', 'FAQ')

    SiteSetting.objects.get_or_create(
        site_name='GrowLeaf Digital',
        defaults={
            'brand_short_name': 'GrowLeaf',
            'tagline': 'Landing page modern dan siap konversi',
            'description': 'Solusi landing page modern dengan desain hijau gradasi, cepat, responsive, dan siap SEO.',
            'email': 'hello@growleaf.test',
            'phone': '',
            'address': '',
            'is_active': True,
        },
    )

    for order, value, label in [
        (1, '98%', 'Skor kepuasan'),
        (2, '2.4x', 'Potensi konversi'),
        (3, '24/7', 'Online presence'),
    ]:
        HeroStat.objects.get_or_create(value=value, label=label, defaults={'order': order})

    for order, label in [
        (1, 'Mobile-first'),
        (2, 'SEO-ready'),
        (3, 'Fast loading'),
        (4, 'Clean copywriting'),
    ]:
        TrustBadge.objects.get_or_create(label=label, defaults={'order': order})

    for order, icon_label, title, description in [
        (
            1,
            '01',
            'Struktur SEO rapi',
            'Heading semantik, meta tag, canonical URL, dan konten yang mudah dipahami oleh pengguna maupun mesin pencari.',
        ),
        (
            2,
            '02',
            'Desain responsive',
            'Tampilan menyesuaikan desktop, tablet, dan ponsel tanpa kehilangan ritme visual atau kejelasan CTA.',
        ),
        (
            3,
            '03',
            'Konversi terarah',
            'Setiap section membantu pengunjung memahami nilai, melihat bukti, lalu mengambil tindakan berikutnya.',
        ),
    ]:
        Feature.objects.get_or_create(
            title=title,
            defaults={
                'icon_label': icon_label,
                'description': description,
                'order': order,
            },
        )

    for order, description in [
        (1, 'Copy ringkas yang langsung menjawab kebutuhan calon pelanggan.'),
        (2, 'Visual hijau gradasi yang segar tanpa mengorbankan keterbacaan.'),
        (3, 'CTA konsisten untuk mengarahkan visitor ke kontak atau penawaran.'),
    ]:
        SolutionItem.objects.get_or_create(description=description, defaults={'order': order})

    for order, name, role, company, quote in [
        (
            1,
            'Raka Pratama',
            'Founder',
            'Natura Labs',
            'Desainnya bersih, cepat dibuka, dan pesan bisnis kami jadi jauh lebih jelas.',
        ),
        (
            2,
            'Maya Andini',
            'Marketing Lead',
            'GreenSpace',
            'Landing page ini membantu kampanye kami terlihat profesional sejak hari pertama.',
        ),
    ]:
        Testimonial.objects.get_or_create(
            name=name,
            defaults={
                'role': role,
                'company': company,
                'quote': quote,
                'order': order,
            },
        )

    for order, question, answer in [
        (
            1,
            'Apakah landing page ini sudah responsive?',
            'Ya. Layout, tombol, grid, dan spacing sudah disesuaikan untuk layar desktop, tablet, dan mobile.',
        ),
        (
            2,
            'Apakah sudah SEO friendly?',
            'Ya. Halaman memakai HTML semantik, meta description, Open Graph, canonical URL, dan struktur heading yang rapi.',
        ),
        (
            3,
            'Bisa disesuaikan untuk brand saya?',
            'Bisa. Nama brand, copywriting, CTA, warna, dan section dapat diganti sesuai kebutuhan bisnis.',
        ),
    ]:
        FAQ.objects.get_or_create(question=question, defaults={'answer': answer, 'order': order})


def unseed_home_content(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('website', '0002_herostat_solutionitem_trustbadge_and_more'),
    ]

    operations = [
        migrations.RunPython(seed_home_content, unseed_home_content),
    ]
