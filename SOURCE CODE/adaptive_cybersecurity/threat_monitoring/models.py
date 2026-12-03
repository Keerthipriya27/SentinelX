from django.db import models
from admin_module.models import Node


class Threat(models.Model):

    THREAT_TYPES = [
        ('MALWARE', 'Malware'),
        ('BRUTE_FORCE', 'Brute Force Attack'),
        ('PORT_SCAN', 'Port Scan'),
        ('DOS', 'Denial of Service'),
        ('PHISHING', 'Phishing'),
        ('INTRUSION', 'Network Intrusion'),
        ('SUSPICIOUS_LOGIN', 'Suspicious Login'),
        ('DATA_BREACH', 'Data Breach'),
        ('OTHER', 'Other'),
    ]

    RISK_LEVELS = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('CRITICAL', 'Critical'),
    ]

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('RESOLVED', 'Resolved'),
    ]

    threat_id = models.CharField(
        max_length=20,
        unique=True
    )

    node = models.ForeignKey(
        Node,
        on_delete=models.CASCADE,
        related_name='threats'
    )

    threat_type = models.CharField(
        max_length=30,
        choices=THREAT_TYPES
    )

    threat_severity = models.FloatField(
        default=0.50
    )

    vulnerability = models.FloatField(
        default=0.50
    )

    suspicious_activity = models.FloatField(
        default=0.50
    )

    risk_score = models.FloatField(
        default=0.00
    )

    risk_level = models.CharField(
        max_length=20,
        choices=RISK_LEVELS,
        default='LOW'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    description = models.TextField(
        blank=True
    )

    detected_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.threat_id + " - " + self.threat_type