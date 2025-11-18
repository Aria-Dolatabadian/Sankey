import plotly.graph_objects as go
import numpy as np

# Generate data for a business flow example
# Sources: Marketing Channels
# Targets: Customer Actions -> Final Outcomes

# Define nodes (all unique labels)
labels = [
    # Sources (0-3)
    "Social Media", "Email", "Direct", "Referral",
    # Intermediate (4-6)
    "Website Visits", "Product Views", "Cart Adds",
    # Final outcomes (7-9)
    "Purchases", "Abandoned", "Subscribed"
]

# Define the flows (source index, target index, value)
# Marketing channels -> Website activities
flows = [
    # Social Media flows
    (0, 4, 1200),  # Social Media -> Website Visits
    (0, 5, 800),  # Social Media -> Product Views


    # Email flows
    (1, 4, 900),  # Email -> Website Visits
    (1, 5, 600),  # Email -> Product Views

    # Direct flows
    (2, 4, 1500),  # Direct -> Website Visits
    (2, 5, 1000),  # Direct -> Product Views

    # Referral flows
    (3, 4, 600),  # Referral -> Website Visits
    (3, 5, 400),  # Referral -> Product Views

    # Website activities -> Cart
    (4, 6, 800),  # Website Visits -> Cart Adds
    (5, 6, 1200),  # Product Views -> Cart Adds

    # Cart -> Outcomes
    (6, 7, 1400),  # Cart Adds -> Purchases
    (6, 8, 400),  # Cart Adds -> Abandoned
    (6, 9, 200),  # Cart Adds -> Subscribed
]

# Extract source, target, and values
source = [flow[0] for flow in flows]
target = [flow[1] for flow in flows]
value = [flow[2] for flow in flows]

# Define colors for nodes
node_colors = [
    '#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A',  # Sources
    '#98D8C8', '#F7DC6F', '#BB8FCE',  # Intermediate
    '#82E0AA', '#F1948A', '#85C1E2'  # Outcomes
]

# Create the Sankey diagram
fig = go.Figure(data=[go.Sankey(
    node=dict(
        pad=15,
        thickness=20,
        line=dict(color="black", width=0.5),
        label=labels,
        color=node_colors
    ),
    link=dict(
        source=source,
        target=target,
        value=value,
        color='rgba(0,0,0,0.2)'  # Semi-transparent links
    )
)])

# Update layout
fig.update_layout(
    title={
        'text': "Customer Journey Flow - Marketing to Purchase",
        'font': {'size': 20, 'color': '#2C3E50'}
    },
    font=dict(size=12, color='#2C3E50'),
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=600,
    margin=dict(l=20, r=20, t=60, b=20)
)

# Show the diagram
fig.show()

# Print summary statistics
print("\n=== Flow Summary ===")
print(f"Total number of nodes: {len(labels)}")
print(f"Total number of flows: {len(flows)}")
print(f"Total flow value: {sum(value):,}")
print("\nTop 3 flows:")
sorted_flows = sorted(zip(flows, value), key=lambda x: x[1], reverse=True)
for (src, tgt, _), val in sorted_flows[:3]:
    print(f"  {labels[src]} → {labels[tgt]}: {val:,}")
