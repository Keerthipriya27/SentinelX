from django.db import models
from admin_module.models import Node


class NetworkLink(models.Model):

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
    ]

    source_node = models.ForeignKey(
        Node,
        on_delete=models.CASCADE,
        related_name='outgoing_links'
    )

    destination_node = models.ForeignKey(
        Node,
        on_delete=models.CASCADE,
        related_name='incoming_links'
    )

    connection_strength = models.FloatField(
        default=0.50
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            self.source_node.node_id
            + ' ↔ '
            + self.destination_node.node_id
        )

    class Meta:
        unique_together = (
            'source_node',
            'destination_node'
        )

class DecisionHistory(models.Model):

    threat_id = models.CharField(max_length=20)

    node_id = models.CharField(max_length=20)

    node_name = models.CharField(max_length=100)

    threat_type = models.CharField(max_length=50)

    risk_score = models.FloatField(default=0.00)

    risk_level = models.CharField(max_length=20)

    policy_name = models.CharField(max_length=100)

    action = models.CharField(max_length=20)

    utility_score = models.FloatField(default=0.00)

    decision_reason = models.TextField(blank=True)

    mitigation_status = models.CharField(
        max_length=20,
        default='COMPLETED'
    )

    mitigation_result = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.threat_id + " - " + self.action

class MitigationRecord(models.Model):

    STATUS_CHOICES = [
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    ]

    threat_id = models.CharField(max_length=20)
    node_id = models.CharField(max_length=20)
    node_name = models.CharField(max_length=100)

    threat_type = models.CharField(max_length=50)

    risk_score = models.FloatField(default=0.00)
    risk_level = models.CharField(max_length=20)

    policy_name = models.CharField(max_length=100)
    action = models.CharField(max_length=20)

    mitigation_result = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='COMPLETED'
    )

    executed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            self.threat_id
            + ' - '
            + self.action
        )