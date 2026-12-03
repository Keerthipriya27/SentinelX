from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count, Max
from admin_module.models import Node
from .models import Threat

# Create your views here.

def login_view(request):

    if request.session.get('monitor_logged_in'):
        return redirect('threat_monitoring_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == 'monitor' and password == 'monitor123':

            request.session['monitor_logged_in'] = True
            request.session['monitor_username'] = username

            return redirect(
                'threat_monitoring_dashboard'
            )

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(
        request,
        'threat_monitoring/login.html'
    )


def logout_view(request):

    request.session.flush()

    return redirect(
        'threat_login'
    )

def dashboard(request):

    if not request.session.get('monitor_logged_in'):

        return redirect('threat_login')


    # ==========================================
    # NETWORK NODE STATISTICS
    # ==========================================

    total_nodes = Node.objects.count()

    active_nodes = Node.objects.filter(
        status='ACTIVE'
    ).count()


    # ==========================================
    # THREAT STATISTICS
    # ==========================================

    total_threats = Threat.objects.count()

    active_threats = Threat.objects.filter(
        status='ACTIVE'
    ).count()

    resolved_threats = Threat.objects.filter(
        status='RESOLVED'
    ).count()


    # ==========================================
    # RISK LEVEL STATISTICS
    # ==========================================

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


    # ==========================================
    # RECENT THREATS
    # ==========================================

    recent_threats = Threat.objects.select_related(
        'node'
    ).order_by(
        '-detected_at'
    )[:5]


    # ==========================================
    # LATEST RISK SCORE
    # ==========================================

    latest_risk = Threat.objects.aggregate(
        latest_risk=Max('risk_score')
    )['latest_risk']


    if latest_risk is None:

        latest_risk = 0.00


    # ==========================================
    # CONTEXT
    # ==========================================

    context = {

        'username': request.session.get(
            'monitor_username',
            'Monitor'
        ),

        # Nodes
        'total_nodes': total_nodes,
        'active_nodes': active_nodes,

        # Threats
        'total_threats': total_threats,
        'active_threats': active_threats,
        'resolved_threats': resolved_threats,

        # Risk levels
        'low_threats': low_threats,
        'medium_threats': medium_threats,
        'high_threats': high_threats,
        'critical_threats': critical_threats,

        # Recent threats
        'recent_threats': recent_threats,

        # Latest risk
        'latest_risk': latest_risk,
    }


    return render(
        request,
        'threat_monitoring/dashboard.html',
        context
    )
def node_list(request):

    if not request.session.get('monitor_logged_in'):
        return redirect('threat_login')

    nodes = Node.objects.all().order_by('-created_at')

    context = {
        'username': request.session.get(
            'monitor_username',
            'Monitor'
        ),
        'nodes': nodes
    }

    return render(
        request,
        'threat_monitoring/node_list.html',
        context
    )

def threat_list(request):

    if not request.session.get('monitor_logged_in'):
        return redirect('threat_login')

    threats = Threat.objects.all().select_related('node').order_by('-detected_at')

    context = {
        'username': request.session.get(
            'monitor_username',
            'Monitor'
        ),
        'threats': threats
    }

    return render(
        request,
        'threat_monitoring/threat_list.html',
        context
    )

def add_threat(request):

    if not request.session.get('monitor_logged_in'):
        return redirect('threat_login')

    nodes = Node.objects.filter(status='ACTIVE').order_by('node_id')

    if request.method == 'POST':

        threat_id = request.POST.get('threat_id')
        node_id = request.POST.get('node')
        threat_type = request.POST.get('threat_type')
        threat_severity = float(request.POST.get('threat_severity'))
        vulnerability = float(request.POST.get('vulnerability'))
        suspicious_activity = float(request.POST.get('suspicious_activity'))
        description = request.POST.get('description')

        risk_score = (
            (0.5 * threat_severity) +
            (0.3 * vulnerability) +
            (0.2 * suspicious_activity)
        )

        if risk_score <= 0.30:
            risk_level = 'LOW'
        elif risk_score <= 0.60:
            risk_level = 'MEDIUM'
        elif risk_score <= 0.80:
            risk_level = 'HIGH'
        else:
            risk_level = 'CRITICAL'

        Threat.objects.create(
            threat_id=threat_id,
            node_id=node_id,
            threat_type=threat_type,
            threat_severity=threat_severity,
            vulnerability=vulnerability,
            suspicious_activity=suspicious_activity,
            risk_score=risk_score,
            risk_level=risk_level,
            status='ACTIVE',
            description=description
        )

        messages.success(
            request,
            'Threat added successfully.'
        )

        return redirect('threat_list')

    context = {
        'username': request.session.get(
            'monitor_username',
            'Monitor'
        ),
        'nodes': nodes,
        'threat_types': Threat.THREAT_TYPES
    }

    return render(
        request,
        'threat_monitoring/threat_form.html',
        context
    )

def risk_analysis(request):

    if not request.session.get('monitor_logged_in'):
        return redirect('threat_login')

    threats = Threat.objects.all().select_related('node').order_by('-detected_at')

    context = {
        'username': request.session.get(
            'monitor_username',
            'Monitor'
        ),
        'threats': threats
    }

    return render(
        request,
        'threat_monitoring/risk_analysis.html',
        context
    )

def threat_history(request):

    if not request.session.get('monitor_logged_in'):
        return redirect('threat_login')

    threats = Threat.objects.all().select_related('node').order_by('-detected_at')

    context = {
        'username': request.session.get(
            'monitor_username',
            'Monitor'
        ),
        'threats': threats
    }

    return render(
        request,
        'threat_monitoring/threat_history.html',
        context
    )

def network_status(request):

    if not request.session.get('monitor_logged_in'):
        return redirect('threat_login')

    nodes = Node.objects.annotate(
        threat_count=Count('threats'),
        highest_risk=Max('threats__risk_score')
    ).order_by('node_id')

    context = {
        'username': request.session.get(
            'monitor_username',
            'Monitor'
        ),
        'nodes': nodes
    }

    return render(
        request,
        'threat_monitoring/network_status.html',
        context
    )