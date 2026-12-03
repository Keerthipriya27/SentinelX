# Requirements

	Django==2.2.7
	MySQL=8.0




# Adaptive Policy-Oriented Cybersecurity

## Project Title

Adaptive Policy-Oriented Cybersecurity: A Decentralized Framework Using Message Passing Algorithms for Dynamic Threat Mitigation

## 1. WHAT IS THIS PROJECT?

This project is an academic cybersecurity prototype.

The main idea is simple. A cyber threat happens on one network node. The system calculates how dangerous the threat is. Then it looks at connected neighboring nodes and uses their security information. After that, it calculates a network-aware belief and uses the Max-Sum optimization method to select a suitable security policy. Finally, the selected action is simulated as a mitigation response and the complete decision is stored in history.

The project mainly uses Belief Propagation and Max-Sum Message Passing. The Message Passing stage is used to clearly show how security information moves between connected nodes.

## 2. EASY REAL-WORLD EXAMPLE

Imagine a company network containing a Web Server, Database Server, Employee Computer, Security Camera, and Main Router.

The Web Server is connected to the Database Server. The Security Camera is also connected to the Web Server.

Now suppose an attacker creates a Denial of Service attack on the Web Server. The Web Server becomes high risk.

The system does not only look at the Web Server. It also asks what is happening around the Web Server.

The connected nodes provide security information.

For example, suppose the Security Camera also has a suspicious intrusion. The Web Server can receive information from the Security Camera because they are connected.

This does not mean that the Security Camera is attacked, therefore the Web Server is attacked. Instead, it means that the Security Camera has a risky condition and, because it is connected to the Web Server, its condition becomes useful evidence for the Web Server's network-level security calculation.

This is the main idea of decentralized security information sharing.

## 3. MAIN PROJECT FLOW

Network Nodes

↓

Security Policies

↓

Threat Detection

↓

Risk Calculation

↓

Network Topology

↓

Belief Propagation

↓

Message Passing

↓

Max-Sum Optimization

↓

Policy Selection

↓

Mitigation

↓

Decision History

## 4. THREE MAIN MODULES

### Admin Module

The Admin Module contains the basic information required by the whole project. It is used to create network nodes and security policies.

A node contains information such as Node ID, Node Name, Node Type, IP Address, Trust Score, Vulnerability Score, and Status.

A security policy contains information such as Policy Name, Action, Priority, Protection Score, Enforcement Cost, and Enabled Status.

For example, N001 can be Main Router, N002 can be Web Server, N003 can be Database Server, N004 can be Employee PC, and N005 can be Security Camera.

### Threat Monitoring Module

The Threat Monitoring Module is responsible for creating and analysing cyber threats. A threat is connected to a particular network node.

A threat contains Threat ID, Node, Threat Type, Threat Severity, Vulnerability, Suspicious Activity, Risk Score, Risk Level, Status, and Description.

The system calculates the risk score automatically.

### Adaptive Decision Module

This is the main decision-making part of the project. It uses the network topology, Belief Propagation, Message Passing, and Max-Sum Optimization to move from a threat to a security policy.

The main stages are Decision Analysis, Network Topology, Belief Propagation, Message Passing, Max-Sum Optimization, Policy Selection, Mitigation, and Decision History.

## 5. RISK CALCULATION

The project uses this formula:

Risk Score = 0.5 × Threat Severity + 0.3 × Vulnerability + 0.2 × Suspicious Activity

The result is between 0 and 1.

Risk classification:

0.00 to 0.30 = LOW

0.31 to 0.60 = MEDIUM

0.61 to 0.80 = HIGH

0.81 to 1.00 = CRITICAL

## 6. REAL PROJECT EXAMPLE

Suppose TH001 is a Denial of Service attack on N002.

Threat Severity = 0.90

Vulnerability = 0.65

Suspicious Activity = 0.95

Calculation:

Risk Score
= 0.5 × 0.90
+ 0.3 × 0.65
+ 0.2 × 0.95

= 0.450
+ 0.195
+ 0.190

= 0.835

Therefore:

Risk Score = 0.835

Risk Level = CRITICAL

This becomes the local threat belief for N002.

## 7. WHAT IS BELIEF?

Belief is the system's current estimated security or threat condition of a node. It is represented as a value between 0 and 1.

A higher value means a stronger risky condition. A lower value means a weaker risky condition.

For example, a belief of 0.20 represents a low risky condition, 0.60 represents a moderate condition, and 0.90 represents a very high risky condition.

In this project, the risk score is used as the initial local belief. If N002 has risk 0.835, its local belief is 0.835.

Important: belief = 0.835 does not mean that the node is exactly 83.5 percent hacked. It means that, according to the project's calculation, the current threat condition is very high.

## 8. WHAT IS A NEIGHBOR BELIEF?

Suppose N002 is connected to N005.

If N005 has an active threat, the project uses the active threat's risk as the neighbor belief.

If N005 does not have an active threat, the project uses N005's vulnerability score as the neighbor belief.

For example, if N005 has TH002 and TH002 risk is 0.785, then N005's neighbor belief is 0.785.

If N001 has no active threat and its vulnerability is 0.30, then N001's neighbor belief is 0.30.

## 9. WHY DOES A NEIGHBOR INFLUENCE ANOTHER NODE?

Because the nodes are connected.

A risky node can provide useful security information to a connected node.

Imagine an attacker compromises a Web Server and then tries to move toward a Database Server.

Attacker

↓

Web Server N1

↓

Database N2

The Database does not automatically become compromised. It simply receives security evidence from the Web Server and can increase its monitoring or change its security assessment.

Therefore:

N1 has a threat

↓

N1 sends security information

↓

N2 receives the information

↓

N2 updates its network-level security assessment

This is the basic idea behind the message-passing approach.

## 10. CONNECTION STRENGTH AND TRUST

The project uses two important values when information comes from a neighbor.

Connection Strength tells us how strongly two nodes are connected.

Trust Score tells us how much the system trusts the neighboring node.

The project calculates influence as:

Influence = Connection Strength × Trust

For example:

Connection = 0.80

Trust = 0.90

Influence = 0.80 × 0.90 = 0.72

A strong connection and high trust give stronger influence.

## 11. BELIEF PROPAGATION

Belief Propagation is used to update the security belief of a selected node by considering information from neighboring nodes.

The process is:

Selected node

↓

Find connected neighbors

↓

Find each neighbor's belief

↓

Calculate influence

↓

Calculate message

↓

Add all messages

↓

Calculate updated belief

The project uses:

Influence = Connection × Trust

Message = Neighbor Belief × Influence

The prototype then uses:

Updated Belief = (Local Belief + Total Message) / (1 + Total Influence)

The final value is kept between 0 and 1.

## 12. BELIEF PROPAGATION EXAMPLE

Suppose N002 has local belief 0.835 and its neighbors are N001, N003, N004, and N005.

N001:

Belief = 0.30

Connection = 0.90

Trust = 0.95

Influence = 0.90 × 0.95 = 0.855

Message = 0.30 × 0.855 = 0.2565

N003:

Belief = 0.55

Connection = 0.85

Trust = 0.90

Influence = 0.85 × 0.90 = 0.765

Message = 0.55 × 0.765 = 0.42075

N004:

Belief = 0.75

Connection = 0.80

Trust = 0.70

Influence = 0.80 × 0.70 = 0.560

Message = 0.75 × 0.560 = 0.42000

N005:

Belief = 0.785

Connection = 0.60

Trust = 0.60

Influence = 0.60 × 0.60 = 0.360

Message = 0.785 × 0.360 = 0.28260

Total Message:

0.2565 + 0.42075 + 0.42000 + 0.28260 = 1.37985

Total Influence:

0.855 + 0.765 + 0.560 + 0.360 = 2.540

Updated Belief:

(0.835 + 1.37985) / (1 + 2.540)

= 2.21485 / 3.540

≈ 0.626

Therefore the updated belief is approximately 0.626 and the risk level is HIGH.

Why did the value fall from 0.835 to 0.626? Because the weighted neighborhood condition is lower than N002's original local threat condition. This does not mean the original threat disappeared. It means the network-aware estimate is different from the isolated local estimate.

## 13. MESSAGE PASSING

The Message Passing stage explicitly shows the information sent by each neighbor.

The project uses:

Message = Neighbor Belief × Connection Strength × Trust

For N001:

0.30 × 0.90 × 0.95 = 0.2565

For N003:

0.55 × 0.85 × 0.90 = 0.42075

For N004:

0.75 × 0.80 × 0.70 = 0.42000

For N005:

0.785 × 0.60 × 0.60 = 0.28260

Total Message = 1.37985

Total Influence = 2.540

Aggregated Message:

1.37985 / 2.540 ≈ 0.543

Combined Belief:

(0.835 + 0.543) / 2 ≈ 0.689

Therefore the combined belief is approximately 0.689 and the risk level is HIGH.

## 14. WHY N005 IS IMPORTANT IN THE EXAMPLE

N005 has its own active threat TH002. TH002 has risk 0.785.

N005 is connected to N002, so N005 can send information toward N002.

The relationship is:

TH002 on N005

↓

N005 has a high-risk condition

↓

N005 sends a message

↓

N002 receives the message

↓

N002 updates its network-aware security condition

This is an example of how one threat can influence the decision context of another connected node without automatically meaning that both nodes are compromised.

## 15. MAX-SUM OPTIMIZATION

Max-Sum is used to select the security policy.

The question at this stage is:

"Which policy gives the highest utility under the current network condition?"

The project uses:

Utility = Protection Benefit + Trust Benefit + Neighbor Benefit - Enforcement Cost - Conflict Penalty

The system evaluates all enabled policies, such as Allow Trusted Network Traffic, Monitor Suspicious Activity, Restrict Medium Risk Node, Block High Risk Traffic, and Isolate Critical Threat Node.

## 16. MAX-SUM EXAMPLE

Suppose:

Combined Belief = 0.689

Selected Node Trust = 0.80

Aggregated Message ≈ 0.543

For the Block policy:

Protection Score = 0.90

Enforcement Cost = 0.70

Protection Benefit:

0.90 × 0.689125 ≈ 0.620

Trust Benefit:

0.80 × 0.25 = 0.200

Neighbor Benefit:

0.54325 × 0.25 ≈ 0.136

Enforcement Cost:

0.70 × 0.50 = 0.350

Conflict Penalty:

0.000

Utility:

0.620 + 0.200 + 0.136 - 0.350 = 0.606

The example utility results are approximately:

ALLOW = 0.411

MONITOR = 0.599

RESTRICT = 0.603

BLOCK = 0.606

ISOLATE = 0.561

The highest utility is approximately 0.606, so the selected policy is Block High Risk Traffic and the selected action is BLOCK.

## 17. WHY ISOLATE IS NOT AUTOMATICALLY SELECTED?

A common student doubt is: "If the threat is very dangerous, why do we not always choose ISOLATE?"

The answer is that the project does not choose a policy only from the protection score. It also considers enforcement cost and other factors.

Isolation has very high protection, but it also has very high enforcement cost. Therefore its final utility can be lower than another policy.

This is why Max-Sum is useful: it balances different decision factors before selecting the final policy.

## 18. POLICY SELECTION

The Policy Selection stage displays the policy selected by Max-Sum.

It uses the Threat ID, Policy ID, Combined Belief, Risk Level, Policy Name, Action, Priority, Protection Score, Enforcement Cost, and Decision Reason.

The important idea is that this page should display the result produced by Max-Sum rather than independently choosing an unrelated policy.

## 19. MITIGATION

The Mitigation stage represents the final security response.

The current project is an academic simulation.

It does not change a real firewall, block a real IP address, disconnect a real server, or isolate a real device.

Instead, it records what action would be performed.

For example, if the action is BLOCK, the system records that suspicious traffic associated with the selected threat would be blocked.

If the action is ISOLATE, the system records that the selected node would be isolated in the simulation.

## 20. DECISION HISTORY

After mitigation is executed, the system records the completed decision.

The history contains information such as Threat ID, Node, Threat Type, Risk Score, Risk Level, Policy, Action, Utility, Decision Reason, Mitigation Status, Mitigation Result, and Date and Time.

This makes the complete decision traceable.

## 21. COMPLETE PROJECT EXAMPLE

The easiest example to explain to a student is this.

TH001 happens on N002.

N002 is the Web Server.

Its threat severity is 0.90, vulnerability is 0.65, and suspicious activity is 0.95.

The risk score becomes 0.835, so the initial risk level is CRITICAL.

The system then checks the network topology. N002 is connected to N001, N003, N004, and N005.

N005 also has TH002 with risk 0.785.

The system calculates messages from all neighbors.

Belief Propagation produces an updated belief of about 0.626 in the current prototype.

Message Passing produces an aggregated neighbor message of about 0.543 and a combined belief of about 0.689.

Max-Sum evaluates all five policies.

The highest utility is about 0.606.

Therefore the selected policy is Block High Risk Traffic and the selected action is BLOCK.

The mitigation is simulated.

The completed decision is stored in Decision History.

## 22. WHAT THE PROJECT IS TRYING TO PROVE

The project demonstrates that security decisions do not have to depend only on the local condition of a single node.

The system can use information from connected nodes. It can calculate how strongly that information should influence the selected node. It can combine local and neighboring information. It can evaluate different security policies. It can choose a policy based on utility. It can then simulate and record the resulting security action.

In simple words:

"First understand the threat, then understand the neighborhood, then optimize the response."

## 23. WHAT IS Q IN DJANGO?

The project uses:

from django.db.models import Q

Q is used to create database queries with logical conditions such as OR.

For example:

Q(source_node=local_node) | Q(destination_node=local_node)

means:

Find network links where the selected node is the source OR the destination.

This is important because a network connection can be stored in either direction.

For N002, the system must find connections such as N001 to N002 and N002 to N003. Both are connections of N002.

Therefore Q helps the project correctly find all neighboring connections.

## 24. IMPORTANT DIFFERENCE BETWEEN RISK AND BELIEF

Risk and belief are related but should not be explained as exactly the same concept.

Risk is the calculated threat condition based on threat attributes.

Belief is the estimated security condition used by the decision process.

In the current prototype, initial local belief is taken from the threat risk, while neighbor belief is taken from active threat risk or vulnerability.

Therefore risk becomes an important input to the belief calculation.

## 25. IMPORTANT NOTE ABOUT THIS PROJECT

This is an academic prototype.

The Belief Propagation and Message Passing calculations are simplified, project-specific weighted calculations designed to clearly demonstrate decentralized security reasoning.

The current system does not claim to be a production cybersecurity controller.

The mitigation stage is only a simulation.

The project focuses on understanding and demonstrating Threat Risk, Network Relationships, Trust, Belief, Message Passing, Max-Sum Optimization, Policy Selection, Mitigation Simulation, and Decision History.

## 26. TECHNOLOGY USED

Python is used for the backend programming.

Django is used for the web application.

MySQL is used for persistent database storage.

HTML, CSS, and JavaScript are used for the user interface.

The application contains separate functional areas for Admin, Threat Monitoring, and Adaptive Decision.

## 27. PROJECT STRUCTURE

adaptive_cybersecurity/

    manage.py

    adaptive_cybersecurity/

    admin_module/

    threat_monitoring/

    adaptive_decision/

    templates/

    static/

        css/

        js/

        images/

## 28. HOW TO RUN THE PROJECT

Create or activate the Python environment.

Install the required project packages.

Configure the MySQL database in Django settings.

Apply database migrations.

Start the Django development server.

Open the application in a web browser.

The main page should open first.

From the main page, select the required module.

Login using the predefined module credentials.

## 29. MAIN DEMONSTRATION FLOW

For a good student demonstration, use the following sequence.

Open Main Page.

Open Admin Module.

Show the five network nodes.

Show the security policies.

Open Threat Monitoring.

Create or show TH001 and TH002.

Show Risk Analysis.

Open Network Topology.

Show the complex network connections.

Open Adaptive Decision.

Select TH001.

Show Belief Propagation.

Explain every neighbor calculation.

Show Message Passing.

Explain total message and aggregated message.

Open Max-Sum.

Explain every policy utility.

Show the selected policy.

Open Policy Selection.

Open Mitigation.

Execute the simulation.

Open Decision History.

Show the stored result.

## 30. SIMPLE VIVA QUESTIONS

What is the main purpose of the project?

The purpose is to support adaptive cybersecurity decisions using decentralized network information and message-passing algorithms.

Why is Belief Propagation used?

It is used to combine information from a node and its neighbors to estimate a network-aware security condition.

Why is Message Passing used?

It explicitly represents security information exchanged from neighboring nodes.

Why is trust used?

Trust controls how strongly information from a neighboring node influences the selected node.

Why is connection strength used?

It represents how strongly two nodes are connected and affects their influence on each other.

Why is Max-Sum used?

It evaluates available security policies and selects the policy with the highest utility.

Why is the highest protection policy not always selected?

Because the utility calculation also considers enforcement cost and other factors.

Does a high-risk neighbor mean that the selected node is also attacked?

No. It means the selected node receives security evidence from that neighbor and uses it in its network-aware calculation.

What happens during mitigation?

The project simulates the selected security response and records the result.

Does the project change a real firewall?

No. It is an academic simulation.

## 31. ONE-MINUTE PROJECT EXPLANATION

"This project is an adaptive cybersecurity decision system. First, we create network nodes and security policies. Then we create a cyber threat and calculate its risk using severity, vulnerability, and suspicious activity. After that, we check the network topology and identify the neighboring nodes. Belief Propagation and Message Passing use information from those neighbors along with connection strength and trust to calculate a network-aware belief. Next, Max-Sum evaluates all available security policies using protection, trust, neighbor information, enforcement cost, and conflict penalty. The policy with the highest utility is selected. The system then simulates the mitigation action and stores the complete decision in history. The main idea is to use local threat information plus neighboring information to make a decentralized security decision."

## 32. FINAL IDEA TO REMEMBER

THREAT

↓

RISK

↓

NEIGHBORS

↓

BELIEF

↓

MESSAGE

↓

COMBINED BELIEF

↓

MAX-SUM UTILITY

↓

POLICY

↓

MITIGATION

↓

HISTORY

The easiest sentence to remember is:

"Detect the threat, understand the network, exchange information, calculate the best policy, and record the response."
