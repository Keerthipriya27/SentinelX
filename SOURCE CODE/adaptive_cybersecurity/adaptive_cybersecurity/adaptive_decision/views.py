from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q

from .models import NetworkLink, DecisionHistory, MitigationRecord


def login_view(request):

    if request.session.get('decision_logged_in'):
        return redirect('decision_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == 'decision' and password == 'decision123':

            request.session['decision_logged_in'] = True
            request.session['decision_username'] = username

            return redirect('decision_dashboard')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(
        request,
        'adaptive_decision/login.html'
    )


def logout_view(request):

    request.session.flush()

    return redirect('index')
def dashboard(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from admin_module.models import Node, SecurityPolicy
    from threat_monitoring.models import Threat
    from .models import NetworkLink, DecisionHistory

    total_nodes = Node.objects.count()

    active_nodes = Node.objects.filter(
        status='ACTIVE'
    ).count()

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).count()

    critical_threats = Threat.objects.filter(
        status='ACTIVE',
        risk_level='CRITICAL'
    ).count()

    active_policies = SecurityPolicy.objects.filter(
        enabled=True
    ).count()

    active_links = NetworkLink.objects.filter(
        status='ACTIVE'
    ).count()

    total_decisions = DecisionHistory.objects.count()

    decision_analysis_ready = active_threats > 0

    network_topology_ready = (
        active_nodes >= 2 and
        active_links > 0
    )

    belief_propagation_ready = (
        active_threats > 0 and
        active_links > 0
    )

    message_passing_ready = (
        active_threats > 0 and
        active_links > 0
    )

    max_sum_ready = (
        active_threats > 0 and
        active_policies > 0
    )

    policy_selection_ready = (
        active_threats > 0 and
        active_policies > 0
    )

    mitigation_ready = (
        active_threats > 0 and
        active_policies > 0
    )

    decision_history_ready = total_decisions > 0

    if active_threats > 0 and active_policies > 0:

        engine_message = (
            'Ready for decentralized security processing'
        )

        engine_class = 'online'

    elif active_threats == 0:

        engine_message = (
            'Waiting for an active threat'
        )

        engine_class = 'pending'

    elif active_policies == 0:

        engine_message = (
            'Waiting for an enabled security policy'
        )

        engine_class = 'pending'

    else:

        engine_message = (
            'Waiting for required network information'
        )

        engine_class = 'pending'

    context = {

        'username': request.session.get(
            'decision_username',
            'decision'
        ),

        'total_nodes': total_nodes,

        'active_nodes': active_nodes,

        'active_threats': active_threats,

        'critical_threats': critical_threats,

        'active_policies': active_policies,

        'active_links': active_links,

        'total_decisions': total_decisions,

        'decision_analysis_ready':
            decision_analysis_ready,

        'network_topology_ready':
            network_topology_ready,

        'belief_propagation_ready':
            belief_propagation_ready,

        'message_passing_ready':
            message_passing_ready,

        'max_sum_ready':
            max_sum_ready,

        'policy_selection_ready':
            policy_selection_ready,

        'mitigation_ready':
            mitigation_ready,

        'decision_history_ready':
            decision_history_ready,

        'engine_message':
            engine_message,

        'engine_class':
            engine_class,
    }

    return render(
        request,
        'adaptive_decision/dashboard.html',
        context
    )

def network_topology(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from admin_module.models import Node

    nodes = Node.objects.filter(
        status='ACTIVE'
    ).order_by('node_id')

    links = NetworkLink.objects.filter(
        status='ACTIVE'
    ).select_related(
        'source_node',
        'destination_node'
    ).order_by('source_node__node_id')

    network_data = []

    for node in nodes:

        neighbors = []

        for link in links:

            if link.source_node_id == node.id:

                neighbors.append(
                    link.destination_node
                )

            elif link.destination_node_id == node.id:

                neighbors.append(
                    link.source_node
                )

        network_data.append({
            'node': node,
            'neighbors': neighbors
        })

    context = {
        'username': request.session.get(
            'decision_username',
            'decision'
        ),

        'nodes': nodes,

        'links': links,

        'network_data': network_data,
    }

    return render(
        request,
        'adaptive_decision/network_topology.html',
        context
    )

def decision_analysis(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from admin_module.models import Node, SecurityPolicy
    from threat_monitoring.models import Threat

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).select_related(
        'node'
    ).order_by('-detected_at')

    policies = SecurityPolicy.objects.filter(
        enabled=True
    ).order_by(
        '-priority',
        '-created_at'
    )

    selected_threat = None

    threat_id = request.GET.get('threat')

    if threat_id:

        selected_threat = active_threats.filter(
            threat_id=threat_id
        ).first()

    if selected_threat is None and active_threats.exists():

        selected_threat = active_threats.first()

    severity_contribution = 0
    vulnerability_contribution = 0
    activity_contribution = 0

    if selected_threat:

        severity_contribution = (
            0.5 * selected_threat.threat_severity
        )

        vulnerability_contribution = (
            0.3 * selected_threat.vulnerability
        )

        activity_contribution = (
            0.2 * selected_threat.suspicious_activity
        )

    context = {

        'username': request.session.get(
            'decision_username',
            'decision'
        ),

        'active_threats': active_threats,

        'selected_threat': selected_threat,

        'policies': policies,

        'severity_contribution':
            severity_contribution,

        'vulnerability_contribution':
            vulnerability_contribution,

        'activity_contribution':
            activity_contribution,
    }

    return render(
        request,
        'adaptive_decision/decision_analysis.html',
        context
    )



def add_network_link(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    if request.method != 'POST':
        return redirect('network_topology')

    from admin_module.models import Node

    source_node_id = request.POST.get(
        'source_node'
    )

    destination_node_id = request.POST.get(
        'destination_node'
    )

    connection_strength = request.POST.get(
        'connection_strength'
    )

    if source_node_id == destination_node_id:

        messages.error(
            request,
            'Source and destination nodes must be different.'
        )

        return redirect('network_topology')

    try:

        connection_strength = float(
            connection_strength
        )

    except (TypeError, ValueError):

        messages.error(
            request,
            'Connection strength must be a number.'
        )

        return redirect('network_topology')

    if connection_strength < 0 or connection_strength > 1:

        messages.error(
            request,
            'Connection strength must be between 0.00 and 1.00.'
        )

        return redirect('network_topology')

    source_node = Node.objects.filter(
        id=source_node_id,
        status='ACTIVE'
    ).first()

    destination_node = Node.objects.filter(
        id=destination_node_id,
        status='ACTIVE'
    ).first()

    if not source_node or not destination_node:

        messages.error(
            request,
            'Only active network nodes can be connected.'
        )

        return redirect('network_topology')

    existing_link = NetworkLink.objects.filter(
        Q(
            source_node=source_node,
            destination_node=destination_node
        )
        |
        Q(
            source_node=destination_node,
            destination_node=source_node
        )
    ).exists()

    if existing_link:

        messages.error(
            request,
            'A connection already exists between these nodes.'
        )

        return redirect('network_topology')

    NetworkLink.objects.create(
        source_node=source_node,
        destination_node=destination_node,
        connection_strength=connection_strength,
        status='ACTIVE'
    )

    messages.success(
        request,
        'Network connection added successfully.'
    )

    return redirect('network_topology')

def belief_propagation(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from admin_module.models import Node
    from threat_monitoring.models import Threat

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).select_related(
        'node'
    ).order_by(
        '-detected_at'
    )

    selected_threat = None

    threat_id = request.GET.get('threat_id')

    if threat_id:

        try:

            selected_threat = active_threats.filter(
                id=int(threat_id)
            ).first()

        except (TypeError, ValueError):

            selected_threat = None

    if selected_threat is None and active_threats.exists():

        selected_threat = active_threats.first()

    neighbors_data = []

    local_belief = 0.0
    total_message = 0.0
    total_weight = 0.0

    if selected_threat:

        local_node = selected_threat.node

        links = NetworkLink.objects.filter(
            Q(source_node=local_node) |
            Q(destination_node=local_node),
            status='ACTIVE'
        ).select_related(
            'source_node',
            'destination_node'
        )

        local_belief = selected_threat.risk_score

        for link in links:

            if link.source_node_id == local_node.id:

                neighbor = link.destination_node

            else:

                neighbor = link.source_node

            neighbor_threat = Threat.objects.filter(
                node=neighbor,
                status='ACTIVE'
            ).order_by(
                '-risk_score'
            ).first()

            if neighbor_threat:

                neighbor_belief = neighbor_threat.risk_score

                belief_source = (
                    'Active threat risk'
                )

            else:

                neighbor_belief = (
                    neighbor.vulnerability_score
                )

                belief_source = (
                    'Node vulnerability'
                )

            influence_weight = (
                link.connection_strength
                * neighbor.trust_score
            )

            message_value = (
                neighbor_belief
                * influence_weight
            )

            total_message += message_value

            total_weight += influence_weight

            neighbors_data.append({

                'node': neighbor,

                'connection_strength':
                    link.connection_strength,

                'trust_score':
                    neighbor.trust_score,

                'neighbor_belief':
                    neighbor_belief,

                'belief_source':
                    belief_source,

                'influence_weight':
                    influence_weight,

                'message_value':
                    message_value,

                'neighbor_threat':
                    neighbor_threat,

            })

    if total_weight > 0:

        updated_belief = (
            local_belief + total_message
        ) / (
            1 + total_weight
        )

    else:

        updated_belief = local_belief

    updated_belief = max(
        0.0,
        min(1.0, updated_belief)
    )

    belief_change = (
        updated_belief - local_belief
    )

    if updated_belief <= 0.30:

        updated_level = 'LOW'

    elif updated_belief <= 0.60:

        updated_level = 'MEDIUM'

    elif updated_belief <= 0.80:

        updated_level = 'HIGH'

    else:

        updated_level = 'CRITICAL'

    context = {

        'username': request.session.get(
            'decision_username',
            'decision'
        ),

        'active_threats': active_threats,

        'selected_threat': selected_threat,

        'neighbors_data': neighbors_data,

        'local_belief': local_belief,

        'total_message': total_message,

        'total_weight': total_weight,

        'updated_belief': updated_belief,

        'belief_change': belief_change,

        'updated_level': updated_level,

    }

    return render(
        request,
        'adaptive_decision/belief_propagation.html',
        context
    )
def message_passing(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from admin_module.models import Node
    from threat_monitoring.models import Threat
    from django.db.models import Q
    from .models import NetworkLink

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).select_related(
        'node'
    ).order_by(
        '-detected_at'
    )

    selected_threat = None

    threat_id = request.GET.get('threat_id')

    if threat_id:

        try:
            selected_threat = active_threats.filter(
                id=int(threat_id)
            ).first()

        except (TypeError, ValueError):
            selected_threat = None

    if selected_threat is None and active_threats.exists():
        selected_threat = active_threats.first()

    messages = []

    local_belief = 0.0
    total_message = 0.0
    total_weight = 0.0

    if selected_threat:

        local_node = selected_threat.node

        local_belief = selected_threat.risk_score

        links = NetworkLink.objects.filter(
            Q(source_node=local_node) |
            Q(destination_node=local_node),
            status='ACTIVE'
        ).select_related(
            'source_node',
            'destination_node'
        )

        for link in links:

            if link.source_node_id == local_node.id:
                sender = link.destination_node
            else:
                sender = link.source_node

            neighbor_threat = Threat.objects.filter(
                node=sender,
                status='ACTIVE'
            ).order_by(
                '-risk_score'
            ).first()

            if neighbor_threat:

                sender_belief = neighbor_threat.risk_score
                belief_source = 'Active threat risk'

            else:

                sender_belief = sender.vulnerability_score
                belief_source = 'Node vulnerability'

            influence_weight = (
                link.connection_strength
                * sender.trust_score
            )

            message_value = (
                sender_belief
                * influence_weight
            )

            total_message += message_value
            total_weight += influence_weight

            messages.append({
                'sender': sender,
                'receiver': local_node,
                'connection_strength': link.connection_strength,
                'trust_score': sender.trust_score,
                'sender_belief': sender_belief,
                'belief_source': belief_source,
                'influence_weight': influence_weight,
                'message_value': message_value,
                'neighbor_threat': neighbor_threat,
            })

    if total_weight > 0:

        aggregated_message = (
            total_message / total_weight
        )

    else:

        aggregated_message = local_belief

    aggregated_message = max(
        0.0,
        min(1.0, aggregated_message)
    )

    combined_belief = (
        local_belief + aggregated_message
    ) / 2

    combined_belief = max(
        0.0,
        min(1.0, combined_belief)
    )

    if combined_belief <= 0.30:
        combined_level = 'LOW'
    elif combined_belief <= 0.60:
        combined_level = 'MEDIUM'
    elif combined_belief <= 0.80:
        combined_level = 'HIGH'
    else:
        combined_level = 'CRITICAL'

    context = {
        'username': request.session.get(
            'decision_username',
            'decision'
        ),
        'active_threats': active_threats,
        'selected_threat': selected_threat,
        'messages': messages,
        'local_belief': local_belief,
        'total_message': total_message,
        'total_weight': total_weight,
        'aggregated_message': aggregated_message,
        'combined_belief': combined_belief,
        'combined_level': combined_level,
        'message_count': len(messages),
    }

    return render(
        request,
        'adaptive_decision/message_passing.html',
        context
    )

def max_sum(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from admin_module.models import Node, SecurityPolicy
    from threat_monitoring.models import Threat
    from django.db.models import Q
    from .models import NetworkLink

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).select_related(
        'node'
    ).order_by(
        '-detected_at'
    )

    policies = SecurityPolicy.objects.filter(
        enabled=True
    ).order_by(
        'priority'
    )

    selected_threat = None

    threat_id = request.GET.get('threat_id')

    if threat_id:

        try:
            selected_threat = active_threats.filter(
                id=int(threat_id)
            ).first()

        except (TypeError, ValueError):
            selected_threat = None

    if selected_threat is None and active_threats.exists():
        selected_threat = active_threats.first()

    local_belief = 0.0
    aggregated_message = 0.0
    total_message = 0.0
    total_weight = 0.0

    neighbor_messages = []

    if selected_threat:

        local_node = selected_threat.node

        local_belief = selected_threat.risk_score

        links = NetworkLink.objects.filter(
            Q(source_node=local_node) |
            Q(destination_node=local_node),
            status='ACTIVE'
        ).select_related(
            'source_node',
            'destination_node'
        )

        for link in links:

            if link.source_node_id == local_node.id:
                neighbor = link.destination_node
            else:
                neighbor = link.source_node

            neighbor_threat = Threat.objects.filter(
                node=neighbor,
                status='ACTIVE'
            ).order_by(
                '-risk_score'
            ).first()

            if neighbor_threat:

                neighbor_belief = neighbor_threat.risk_score

            else:

                neighbor_belief = neighbor.vulnerability_score

            influence_weight = (
                link.connection_strength
                * neighbor.trust_score
            )

            message_value = (
                neighbor_belief
                * influence_weight
            )

            total_message += message_value
            total_weight += influence_weight

            neighbor_messages.append({
                'node': neighbor,
                'belief': neighbor_belief,
                'connection_strength': link.connection_strength,
                'trust_score': neighbor.trust_score,
                'message_value': message_value,
            })

    if total_weight > 0:

        aggregated_message = (
            total_message / total_weight
        )

    else:

        aggregated_message = local_belief

    aggregated_message = max(
        0.0,
        min(1.0, aggregated_message)
    )

    combined_belief = (
        local_belief + aggregated_message
    ) / 2

    combined_belief = max(
        0.0,
        min(1.0, combined_belief)
    )

    policy_results = []

    selected_node_trust = 0.50

    if selected_threat:
        selected_node_trust = selected_threat.node.trust_score

    for policy in policies:

        protection_benefit = (
            policy.protection_score
            * combined_belief
        )

        trust_benefit = (
            selected_node_trust
            * 0.25
        )

        neighbor_benefit = (
            aggregated_message
            * 0.25
        )

        enforcement_cost = (
            policy.enforcement_cost
            * 0.50
        )

        conflict_penalty = 0.0

        if combined_belief <= 0.30:

            if policy.action in ['BLOCK', 'ISOLATE']:
                conflict_penalty = 0.20

        elif combined_belief > 0.80:

            if policy.action in ['ALLOW', 'MONITOR']:
                conflict_penalty = 0.25

        elif combined_belief > 0.60:

            if policy.action == 'ALLOW':
                conflict_penalty = 0.15

        utility = (
            protection_benefit
            + trust_benefit
            + neighbor_benefit
            - enforcement_cost
            - conflict_penalty
        )

        policy_results.append({
            'policy': policy,
            'protection_benefit': protection_benefit,
            'trust_benefit': trust_benefit,
            'neighbor_benefit': neighbor_benefit,
            'enforcement_cost': enforcement_cost,
            'conflict_penalty': conflict_penalty,
            'utility': utility,
        })

    policy_results.sort(
        key=lambda item: item['utility'],
        reverse=True
    )

    selected_policy = None

    if policy_results:
        selected_policy = policy_results[0]

    context = {
        'username': request.session.get(
            'decision_username',
            'decision'
        ),
        'active_threats': active_threats,
        'selected_threat': selected_threat,
        'neighbor_messages': neighbor_messages,
        'local_belief': local_belief,
        'aggregated_message': aggregated_message,
        'combined_belief': combined_belief,
        'selected_node_trust': selected_node_trust,
        'policy_results': policy_results,
        'selected_policy': selected_policy,
    }

    return render(
        request,
        'adaptive_decision/max_sum.html',
        context
    )

def policy_selection(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from django.db.models import Q
    from django.urls import reverse

    from admin_module.models import SecurityPolicy
    from threat_monitoring.models import Threat
    from .models import NetworkLink

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).select_related(
        'node'
    ).order_by(
        '-detected_at'
    )

    selected_threat = None
    selected_policy = None

    threat_id = request.GET.get('threat_id')
    policy_id = request.GET.get('policy_id')

    # -------------------------------------------------
    # SELECT THREAT
    # -------------------------------------------------

    if threat_id:

        try:

            selected_threat = active_threats.filter(
                id=int(threat_id)
            ).first()

        except (TypeError, ValueError):

            selected_threat = None

    if selected_threat is None and active_threats.exists():

        selected_threat = active_threats.first()

    # -------------------------------------------------
    # CALCULATE NETWORK BELIEF
    # -------------------------------------------------

    local_belief = 0.0
    aggregated_message = 0.0
    combined_belief = 0.0

    if selected_threat:

        local_node = selected_threat.node

        local_belief = selected_threat.risk_score

        links = NetworkLink.objects.filter(
            Q(source_node=local_node) |
            Q(destination_node=local_node),
            status='ACTIVE'
        ).select_related(
            'source_node',
            'destination_node'
        )

        total_message = 0.0
        total_weight = 0.0

        for link in links:

            if link.source_node_id == local_node.id:

                neighbor = link.destination_node

            else:

                neighbor = link.source_node

            neighbor_threat = Threat.objects.filter(
                node=neighbor,
                status='ACTIVE'
            ).order_by(
                '-risk_score'
            ).first()

            if neighbor_threat:

                neighbor_belief = neighbor_threat.risk_score

            else:

                neighbor_belief = neighbor.vulnerability_score

            influence_weight = (
                link.connection_strength
                * neighbor.trust_score
            )

            message_value = (
                neighbor_belief
                * influence_weight
            )

            total_message += message_value
            total_weight += influence_weight

        if total_weight > 0:

            aggregated_message = (
                total_message / total_weight
            )

        else:

            aggregated_message = local_belief

        combined_belief = (
            local_belief
            + aggregated_message
        ) / 2

        combined_belief = max(
            0.0,
            min(1.0, combined_belief)
        )

    # -------------------------------------------------
    # DETERMINE RISK LEVEL
    # -------------------------------------------------

    if combined_belief <= 0.30:

        risk_level = 'LOW'

    elif combined_belief <= 0.60:

        risk_level = 'MEDIUM'

    elif combined_belief <= 0.80:

        risk_level = 'HIGH'

    else:

        risk_level = 'CRITICAL'

    # -------------------------------------------------
    # GET POLICY SELECTED BY MAX-SUM
    # -------------------------------------------------

    if policy_id:

        try:

            selected_policy = SecurityPolicy.objects.filter(
                id=int(policy_id),
                enabled=True
            ).first()

        except (TypeError, ValueError):

            selected_policy = None

    # -------------------------------------------------
    # IF NO POLICY WAS PASSED FROM MAX-SUM
    # -------------------------------------------------

    if selected_threat and selected_policy is None:

        max_sum_url = reverse('max_sum')

        return redirect(
            max_sum_url
            + '?threat_id='
            + str(selected_threat.id)
        )

    # -------------------------------------------------
    # DECISION EXPLANATION
    # -------------------------------------------------

    decision_reason = ''

    if selected_policy:

        decision_reason = (
            'The Max-Sum Optimization stage evaluated the '
            'available security policies and selected this '
            'policy based on the calculated utility. '
            'The current combined network belief is '
            + format(combined_belief, '.3f')
            + ', corresponding to a '
            + risk_level
            + ' risk level.'
        )

    # -------------------------------------------------
    # CONTEXT
    # -------------------------------------------------

    context = {

        'username': request.session.get(
            'decision_username',
            'decision'
        ),

        'active_threats': active_threats,

        'selected_threat': selected_threat,

        'selected_policy': selected_policy,

        'local_belief': local_belief,

        'aggregated_message': aggregated_message,

        'combined_belief': combined_belief,

        'risk_level': risk_level,

        'decision_reason': decision_reason,

    }

    return render(
        request,
        'adaptive_decision/policy_selection.html',
        context
    )


def decision_history(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    history = DecisionHistory.objects.all().order_by(
        '-created_at'
    )

    total_decisions = history.count()

    block_count = history.filter(
        action='BLOCK'
    ).count()

    isolate_count = history.filter(
        action='ISOLATE'
    ).count()

    context = {
        'username': request.session.get(
            'decision_username',
            'decision'
        ),
        'history': history,
        'total_decisions': total_decisions,
        'block_count': block_count,
        'isolate_count': isolate_count,
    }

    return render(
        request,
        'adaptive_decision/decision_history.html',
        context
    )

def mitigation(request):

    if not request.session.get('decision_logged_in'):
        return redirect('decision_login')

    from admin_module.models import SecurityPolicy
    from threat_monitoring.models import Threat

    threat_id = request.GET.get('threat_id')
    policy_id = request.GET.get('policy_id')

    if not threat_id or not policy_id:
        return redirect('policy_selection')

    try:
        threat_id = int(threat_id)
        policy_id = int(policy_id)

    except (TypeError, ValueError):
        return redirect('policy_selection')

    selected_threat = Threat.objects.filter(
        id=threat_id
    ).select_related(
        'node'
    ).first()

    selected_policy = SecurityPolicy.objects.filter(
        id=policy_id,
        enabled=True
    ).first()

    if not selected_threat or not selected_policy:
        return redirect('policy_selection')

    mitigation_messages = {
        'ALLOW': (
            'Normal network activity would be allowed. '
            'No blocking action is required.'
        ),

        'MONITOR': (
            'The suspicious activity would continue to be '
            'observed without applying a traffic block.'
        ),

        'RESTRICT': (
            'The selected node would be placed under restricted '
            'network operation.'
        ),

        'BLOCK': (
            'Suspicious traffic associated with the selected '
            'threat would be blocked.'
        ),

        'ISOLATE': (
            'The selected node would be isolated from the '
            'network to contain the threat.'
        ),
    }

    mitigation_result = mitigation_messages.get(
        selected_policy.action,
        'Mitigation action prepared.'
    )

    if request.method == 'POST':

        mitigation_record = MitigationRecord.objects.create(

            threat_id=selected_threat.threat_id,

            node_id=selected_threat.node.node_id,

            node_name=selected_threat.node.node_name,

            threat_type=selected_threat.threat_type,

            risk_score=selected_threat.risk_score,

            risk_level=selected_threat.risk_level,

            policy_name=selected_policy.policy_name,

            action=selected_policy.action,

            mitigation_result=mitigation_result,

            status='COMPLETED'
        )

        DecisionHistory.objects.create(

            threat_id=selected_threat.threat_id,

            node_id=selected_threat.node.node_id,

            node_name=selected_threat.node.node_name,

            threat_type=selected_threat.threat_type,

            risk_score=selected_threat.risk_score,

            risk_level=selected_threat.risk_level,

            policy_name=selected_policy.policy_name,

            action=selected_policy.action,

            utility_score=0.00,

            decision_reason=(
                'Policy selected by the adaptive decision engine '
                'and mitigation was completed in simulation.'
            ),

            mitigation_status=mitigation_record.status,

            mitigation_result=mitigation_result
        )

        return redirect('decision_history')

    context = {
        'username': request.session.get(
            'decision_username',
            'decision'
        ),

        'selected_threat': selected_threat,

        'selected_policy': selected_policy,

        'mitigation_result': mitigation_result,
    }

    return render(
        request,
        'adaptive_decision/mitigation.html',
        context
    )