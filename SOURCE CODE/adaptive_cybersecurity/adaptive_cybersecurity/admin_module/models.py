from django.db import models


class Node(models.Model):

    NODE_TYPES = [
        ('SERVER', 'Server'),
        ('ROUTER', 'Router'),
        ('IOT', 'IoT Device'),
        ('WORKSTATION', 'Workstation'),
        ('DATABASE', 'Database Server'),
    ]

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
    ]

    node_id = models.CharField(max_length=20, unique=True)

    node_name = models.CharField(max_length=100)

    node_type = models.CharField(
        max_length=30,
        choices=NODE_TYPES
    )

    ip_address = models.GenericIPAddressField()

    trust_score = models.FloatField(default=0.50)

    vulnerability_score = models.FloatField(default=0.50)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):

        return self.node_id + " - " + self.node_name

class SecurityPolicy(models.Model):

    ACTION_CHOICES = [
        ('ALLOW', 'Allow'),
        ('MONITOR', 'Monitor'),
        ('RESTRICT', 'Restrict'),
        ('BLOCK', 'Block'),
        ('ISOLATE', 'Isolate'),
    ]

    policy_name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES
    )

    priority = models.IntegerField(default=1)

    protection_score = models.FloatField(default=0.50)

    enforcement_cost = models.FloatField(default=1.00)

    enabled = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.policy_name