from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import Project, Category
User = get_user_model()
class ProjectTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="reem",
            email="reem@test.com",
            password="pass123",
            full_name="ريم"
        )
        self.supervisor = User.objects.create_user(
            username="admin",
            email="admin@test.com",
            password="admin123",
            full_name="مشرفة النظام",
            is_supervisor=True
        )
        self.cat = Category.objects.create(name="تصوير")
    def test_add_project_pending(self):
        """رفع مشروع جديد يكون حالته pending"""
        self.client.login(username="reem", password="pass123")
        url = reverse("projects:add_project")
        response = self.client.post(
            url,
            {
                "title": "مشروعي",
                "description": "تفاصيل",
                "category": self.cat.id,
                "governorate": "sanaa",
            },
        )
        self.assertEqual(response.status_code, 302)
        project = Project.objects.get(title="مشروعي")
        self.assertEqual(project.status, Project.STATUS_PENDING)
        self.assertEqual(project.owner, self.user)
    def test_add_project_with_image(self):
        """رفع مشروع مع صورة يتحقق من الحفظ"""
        self.client.login(username="reem", password="pass123")
        img = SimpleUploadedFile("test.jpg", b"filecontent", content_type="image/jpeg")
        response = self.client.post(
            reverse("projects:add_project"),
            {
                "title": "مشروع بالصور",
                "description": "وصف",
                "category": self.cat.id,
                "governorate": "sanaa",
                "images": [img],
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        project = Project.objects.get(title="مشروع بالصور")
        self.assertEqual(project.images.count(), 1)
    def test_supervisor_can_approve(self):
        """المشرفة تقدر توافق على مشروع"""
        project = Project.objects.create(
            title="قيد المراجعة",
            description="...",
            category=self.cat,
            owner=self.user,
            status=Project.STATUS_PENDING,
        )
        self.client.login(username="admin", password="admin123")
        response = self.client.post(
            reverse("projects:approve_project", args=[project.id])
        )
        self.assertEqual(response.status_code, 302)
        project.refresh_from_db()
        self.assertEqual(project.status, Project.STATUS_APPROVED)
        self.assertEqual(project.approved_by, self.supervisor)
    def test_supervisor_can_reject(self):
        """المشرفة تقدر ترفض مشروع"""
        project = Project.objects.create(
            title="قيد المراجعة",
            description="...",
            category=self.cat,
            owner=self.user,
            status=Project.STATUS_PENDING,
        )
        self.client.login(username="admin", password="admin123")
        response = self.client.post(
            reverse("projects:reject_project", args=[project.id])
        )
        self.assertEqual(response.status_code, 302)
        project.refresh_from_db()
        self.assertEqual(project.status, Project.STATUS_REJECTED)
    def test_project_list_only_approved(self):
        """قائمة المشاريع تعرض فقط المقبولة"""
        Project.objects.create(
            title="مقبول", description="...", category=self.cat,
            owner=self.user, status=Project.STATUS_APPROVED
        )
        Project.objects.create(
            title="مرفوض", description="...", category=self.cat,
            owner=self.user, status=Project.STATUS_REJECTED
        )
        response = self.client.get(reverse("projects:project_list"))
        content = response.content.decode()
        self.assertIn("مقبول", content)
        self.assertNotIn("مرفوض", content)
