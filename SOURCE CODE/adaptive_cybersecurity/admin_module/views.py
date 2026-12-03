from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Node, SecurityPolicy
from threat_monitoring.models import Threat



def index(request):
    return render(request, 'index.html')


def login_view(request):
    if request.session.get('admin_logged_in'):
        return redirect('admin_dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
    
        if username == 'admin' and password == 'admin123':
            request.session['admin_logged_in'] = True
            request.session['admin_username'] = username
            return redirect('admin_dashboard')

        else:
            messages.error(request,'Invalid username or password.')

    return render(request,'admin_module/login.html')


def logout_view(request):
    request.session.flush()
    return redirect('admin_login')


def dashboard(request):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login')
    
    # NODE STATISTICS

    total_nodes = Node.objects.count()

    active_nodes = Node.objects.filter(
        status='ACTIVE'
    ).count()

    inactive_nodes = Node.objects.filter(
        status='INACTIVE'
    ).count()

    # POLICY STATISTICS

    total_policies = SecurityPolicy.objects.count()

    active_policies = SecurityPolicy.objects.filter(
        enabled=True
    ).count()

    inactive_policies = SecurityPolicy.objects.filter(
        enabled=False
    ).count()


    # THREAT STATISTICS

    detected_threats = Threat.objects.count()

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).count()

    mitigated_threats = Threat.objects.filter(
        status='RESOLVED'
    ).count()

    # THREAT LEVEL STATISTICS
 
    low_threats = Threat.objects.filter(
        risk_level='LOW'
    ).count()

    medium_threats = Threat.objects.filter(
        risk_level='MEDIUM'
    ).count()

    high_threats = Threat.objects.filter(
        risk_level='HIGH'
    ).count()

    critical_threats = Threat.objects.filter(
        risk_level='CRITICAL'
    ).count()

    # RECENT NODES

    recent_nodes = Node.objects.all().order_by(
        '-created_at'
    )[:5]

    # RECENT THREATS

    recent_threats = Threat.objects.select_related(
        'node'
    ).order_by(
        '-detected_at'
    )[:5]

    # RECENT POLICIES

    recent_policies = SecurityPolicy.objects.all().order_by(
        'priority'
    )[:5]

    # CONTEXT

    context = {

        'username': request.session.get(
            'admin_username',
            'Admin'
        ),

        # Nodes
        'total_nodes': total_nodes,
        'active_nodes': active_nodes,
        'inactive_nodes': inactive_nodes,

        # Policies
        'total_policies': total_policies,
        'active_policies': active_policies,
        'inactive_policies': inactive_policies,

        # Threats
        'detected_threats': detected_threats,
        'active_threats': active_threats,
        'mitigated_threats': mitigated_threats,

        # Threat levels
        'low_threats': low_threats,
        'medium_threats': medium_threats,
        'high_threats': high_threats,
        'critical_threats': critical_threats,

        # Recent records
        'recent_nodes': recent_nodes,
        'recent_threats': recent_threats,
        'recent_policies': recent_policies,
    }


    return render(
        request,
        'admin_module/dashboard.html',
        context
    )


def node_list(request):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    nodes = Node.objects.all().order_by(
        '-created_at'
    )


    context = {

        'username': request.session.get(
            'admin_username',
            'Admin'
        ),

        'nodes': nodes

    }


    return render(
        request,
        'admin_module/node_list.html',
        context
    )


def add_node(request):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    if request.method == 'POST':

        node_id = request.POST.get('node_id')
        node_name = request.POST.get('node_name')
        node_type = request.POST.get('node_type')
        ip_address = request.POST.get('ip_address')

        trust_score = request.POST.get(
            'trust_score'
        )

        vulnerability_score = request.POST.get(
            'vulnerability_score'
        )

        status = request.POST.get('status')


        if Node.objects.filter(
            node_id=node_id
        ).exists():

            messages.error(
                request,
                'Node ID already exists.'
            )

            return redirect('add_node')


        Node.objects.create(

            node_id=node_id,

            node_name=node_name,

            node_type=node_type,

            ip_address=ip_address,

            trust_score=trust_score,

            vulnerability_score=vulnerability_score,

            status=status

        )


        messages.success(
            request,
            'Network node added successfully.'
        )


        return redirect('node_list')


    context = {

        'username': request.session.get(
            'admin_username',
            'Admin'
        )

    }


    return render(
        request,
        'admin_module/node_form.html',
        context
    )


def edit_node(request, node_id):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    node = get_object_or_404(
        Node,
        id=node_id
    )


    if request.method == 'POST':

        node.node_id = request.POST.get(
            'node_id'
        )

        node.node_name = request.POST.get(
            'node_name'
        )

        node.node_type = request.POST.get(
            'node_type'
        )

        node.ip_address = request.POST.get(
            'ip_address'
        )

        node.trust_score = request.POST.get(
            'trust_score'
        )

        node.vulnerability_score = request.POST.get(
            'vulnerability_score'
        )

        node.status = request.POST.get(
            'status'
        )


        node.save()


        messages.success(
            request,
            'Network node updated successfully.'
        )


        return redirect('node_list')


    context = {

        'username': request.session.get(
            'admin_username',
            'Admin'
        ),

        'node': node

    }


    return render(
        request,
        'admin_module/node_form.html',
        context
    )


def delete_node(request, node_id):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    node = get_object_or_404(
        Node,
        id=node_id
    )


    if request.method == 'POST':

        node.delete()


        messages.success(
            request,
            'Network node deleted successfully.'
        )


    return redirect('node_list')


def policy_list(request):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    policies = SecurityPolicy.objects.all().order_by(
        'priority'
    )


    context = {

        'username': request.session.get(
            'admin_username',
            'Admin'
        ),

        'policies': policies

    }


    return render(
        request,
        'admin_module/policy_list.html',
        context
    )


def add_policy(request):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    if request.method == 'POST':

        policy_name = request.POST.get(
            'policy_name'
        )

        description = request.POST.get(
            'description'
        )

        action = request.POST.get(
            'action'
        )

        priority = request.POST.get(
            'priority'
        )

        protection_score = request.POST.get(
            'protection_score'
        )

        enforcement_cost = request.POST.get(
            'enforcement_cost'
        )

        enabled = (
            request.POST.get('enabled') == 'on'
        )


        SecurityPolicy.objects.create(

            policy_name=policy_name,

            description=description,

            action=action,

            priority=priority,

            protection_score=protection_score,

            enforcement_cost=enforcement_cost,

            enabled=enabled

        )


        messages.success(
            request,
            'Security policy added successfully.'
        )


        return redirect('policy_list')


    context = {

        'username': request.session.get(
            'admin_username',
            'Admin'
        )

    }


    return render(
        request,
        'admin_module/policy_form.html',
        context
    )


def edit_policy(request, policy_id):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    policy = get_object_or_404(
        SecurityPolicy,
        id=policy_id
    )


    if request.method == 'POST':

        policy.policy_name = request.POST.get(
            'policy_name'
        )

        policy.description = request.POST.get(
            'description'
        )

        policy.action = request.POST.get(
            'action'
        )

        policy.priority = request.POST.get(
            'priority'
        )

        policy.protection_score = request.POST.get(
            'protection_score'
        )

        policy.enforcement_cost = request.POST.get(
            'enforcement_cost'
        )

        policy.enabled = (
            request.POST.get('enabled') == 'on'
        )


        policy.save()


        messages.success(
            request,
            'Security policy updated successfully.'
        )


        return redirect('policy_list')


    context = {

        'username': request.session.get(
            'admin_username',
            'Admin'
        ),

        'policy': policy

    }


    return render(
        request,
        'admin_module/policy_form.html',
        context
    )


def delete_policy(request, policy_id):

    if not request.session.get('admin_logged_in'):

        return redirect('admin_login')


    policy = get_object_or_404(
        SecurityPolicy,
        id=policy_id
    )


    if request.method == 'POST':

        policy.delete()


        messages.success(
            request,
            'Security policy deleted successfully.'
        )


    return redirect('policy_list')