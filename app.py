
import streamlit as st
import math
import plotly.graph_objects as go

st.set_page_config(page_title='Pro Nozzle Calculator', layout='wide', page_icon='💧')
st.title('💧 Professional Spray Engineering Suite')

# Sidebar inputs
st.sidebar.header('Nozzle & Spray Parameters')
angle = st.sidebar.number_input('Spray Angle (°)', 1.0, 180.0, 65.0)
distance = st.sidebar.number_input('Spray Distance (mm)', 1.0, 5000.0, 315.0)
required_width = st.sidebar.number_input('Target Spray Width (mm)', 1.0, 10000.0, 380.0)
n_nozzles = st.sidebar.number_input('Number of Nozzles', 1, 200, 3)
mode = st.sidebar.selectbox('Mode', ['Compute Overlap', 'Compute Nozzle Spacing'])
nozzle_model = st.sidebar.selectbox('Nozzle Type', ['VeeJet', 'FullJet', 'FloodJet', 'ConeJet'])

# Flow & impact
st.sidebar.header('Hydraulic Parameters')
flow = st.sidebar.number_input('Flow per Nozzle (L/min)', 0.1, 500.0, 40.0)
pressure = st.sidebar.number_input('Pressure (bar)', 0.1, 50.0, 3.0)

def impact(flow, pressure):
    return (flow * pressure) / 10

impact_value = impact(flow, pressure)

# Coverage calc
def coverage(angle, distance):
    return 2 * distance * math.tan(math.radians(angle/2))

cov = coverage(angle, distance)

if mode == 'Compute Overlap':
    spacing = st.sidebar.number_input('Nozzle Spacing (mm)', 1.0, 10000.0, 300.0)
    overlap = (1 - spacing / cov) * 100
else:
    overlap = st.sidebar.number_input('Desired Overlap (%)', 0.0, 99.0, 30.0)
    spacing = cov * (1 - overlap/100)

# Output results
st.subheader('Calculated Engineering Results')
st.write(f"**Coverage (per nozzle):** {cov:.2f} mm")
st.write(f"**Nozzle Spacing:** {spacing:.2f} mm")
st.write(f"**Overlap:** {overlap:.2f} %")
st.write(f"**Impact Force:** {impact_value:.2f} kg/cm²")

# Visualization
st.subheader('Spray Pattern Visualization')
fig = go.Figure()

for i in range(n_nozzles):
    x_mid = i * spacing
    fig.add_shape(type='line', x0=x_mid, x1=x_mid-cov/2, y0=distance, y1=0, line=dict(color='blue'))
    fig.add_shape(type='line', x0=x_mid, x1=x_mid+cov/2, y0=distance, y1=0, line=dict(color='blue'))

fig.update_layout(title='Spray Projection', xaxis_title='Width (mm)', yaxis_title='Height (mm)', height=500)
st.plotly_chart(fig, use_container_width=True)

# Export PDF placeholder
def generate_pdf():
    return "PDF-generation-coming-soon"

if st.button('Export PDF Report'):
    st.info('PDF export feature will be implemented in next version.')

st.success('Advanced Spray Engineering Suite Ready!')
