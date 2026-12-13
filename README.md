💧 Coimbatore Surface Water Rejuvenation Framework
An Integrated Smart Solution for Urban Lake Restoration and Water Quality Management

The Coimbatore Surface Water Rejuvenation Framework is a Python-based interactive dashboard built using Streamlit. It proposes an integrated, technology-driven approach to restoring and maintaining urban water bodies in Coimbatore, Tamil Nadu.

The framework combines solar-powered automated cleaning bots, Floating Treatment Wetlands (FTW), Moving Bed Biofilm Reactor (MBBR) technology, and IoT-based water quality monitoring to address surface pollution, nutrient contamination, and illegal waste discharge.

The application provides interactive simulations to evaluate cleaning efficiency, biological purification performance, and water quality alerts.

🌊 Project Overview

Urban lakes and water bodies face increasing environmental pressure due to floating waste, sewage discharge, industrial pollution, and nutrient accumulation.

This project proposes a three-tier rejuvenation strategy:

Clean: Automated solar-powered cleaning bots remove floating plastics and invasive weeds.
Purify: Floating Treatment Wetlands and MBBR systems improve water quality through biological treatment.
Monitor: IoT-enabled monitoring nodes track water quality parameters and identify suspicious discharge events.

The dashboard currently covers six major water bodies in Coimbatore.

🎯 Project Objectives
Develop an integrated framework for urban lake rejuvenation.
Reduce floating waste through automated surface cleaning.
Improve water quality using natural and biological treatment technologies.
Monitor pollution at municipal and industrial discharge points.
Detect abnormal water quality readings and generate alerts.
Provide an interactive simulation platform for evaluating different restoration strategies.
✨ Key Features
1. 🤖 Solar-Powered Automated Cleaning Bots

An interactive fleet-planning simulator for solar-powered surface-cleaning robots.

Features:

Adjustable number of cleaning bots.
Customizable conveyor swath width and cruising speed.
Solar panel capacity and power consumption configuration.
Daily operating time estimation.
Floating debris removal capacity calculation.
60-day floating debris reduction simulation.
Visualization of remaining debris over time.

Performance indicators:

Runtime per bot per day.
Total fleet coverage (hectares/day).
Days required for one complete cleaning pass.
Total waste removal capacity (tonnes/day).

The model incorporates solar efficiency, path efficiency, conveyor fill factor, and daily weed regrowth.

2. 🌿 Floating Treatment Wetlands (FTW) + MBBR

An interactive biological purification simulator combining plant-based treatment and biofilm-based wastewater treatment.

Technologies:

Floating Treatment Wetlands (FTW): Floating platforms supporting aquatic plants that absorb nutrients and provide root surfaces for microbial activity.
Moving Bed Biofilm Reactor (MBBR): Biofilm carriers support microorganisms that help degrade organic pollutants and transform nutrients.

Adjustable parameters:

FTW surface coverage.
MBBR carrier fill percentage.
Average water depth.
Water temperature.
Initial Biochemical Oxygen Demand (BOD).
Total nitrogen (TN).
Total phosphorus (TP).
Dissolved oxygen (DO).
Simulation duration.

Performance indicators:

Estimated days to achieve BOD ≤ 3 mg/L.
Estimated days to achieve DO ≥ 5 mg/L.
Total phosphorus removal percentage.
Water quality trends over the simulation period.

Suggested native macrophytes:

Plant species	Primary role
Typha angustifolia (Cattail)	Nutrient uptake and root-zone biofilm
Canna indica	Nitrogen and phosphorus uptake
Phragmites karka (Reed)	Dense roots and pollutant uptake
Chrysopogon zizanioides (Vetiver)	Deep roots and nutrient uptake
Colocasia esculenta	Nutrient uptake and shading
3. 📡 IoT-Based Water Quality Monitoring

An interactive IoT monitoring dashboard designed to monitor municipal and industrial water discharge points.

Monitoring locations:

Municipal sewage outfall.
Industrial outfall (textile/foundry).
Storm drain inlet.

Water quality parameters:

pH.
Turbidity (NTU).
Total Dissolved Solids (TDS).

Features:

Simulated 24-hour water quality readings at five-minute intervals.
Configurable pH thresholds.
Adjustable turbidity and TDS limits.
Consecutive-reading-based anomaly detection.
Simulated illegal dumping events.
Automatic identification of suspected pollution events.
CSV export of detected alerts.
Interactive water quality trend charts.

The monitoring module demonstrates how abnormal discharge patterns can be identified using sensor-based observations.

🗺️ Target Water Bodies

The dashboard includes six major water bodies in Coimbatore.

Water body	Approximate area
Ukkadam Periyakulam	130 ha
Valankulam	40 ha
Singanallur	288 ha
Kurichi	365 ha
Selvampathy	150 ha
Krishnampathy	140 ha

The application provides an interactive map to visualize the selected water body and compare approximate lake areas.

Note: Coordinates and area measurements are approximate reference values used for demonstration. They should be replaced with verified geographical and survey data before real-world deployment.

🛠️ Technology Stack
Technology	Purpose
Python	Core application development
Streamlit	Interactive web dashboard
NumPy	Numerical calculations and simulations
Pandas	Data processing and analysis
Streamlit Charts	Simulation and monitoring visualizations
Streamlit Maps	Geographic visualization
📂 Project Structure
text
Coimbatore-Water-Rejuvenation/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
│
└── assets/                # Optional images and project resources

⚙️ Installation and Setup
Prerequisites

Make sure you have installed:

Python 3.9 or above
pip (Python package manager)
Git (optional)
Step 1: Clone the repository
bash
git clone https://github.com/your-username/Coimbatore-Water-Rejuvenation.git

Step 2: Navigate to the project directory
bash
cd Coimbatore-Water-Rejuvenation

Step 3: Create a virtual environment
bash
python -m venv venv


Activate it:

Windows:

bash
venv\Scripts\activate


Linux/macOS:

bash
source venv/bin/activate

Step 4: Install dependencies
bash
pip install -r requirements.txt

Step 5: Run the application
bash
streamlit run app.py


The application will open in your default browser, typically at:

text
http://localhost:8501

📦 Dependencies

Create a requirements.txt file containing:

text
numpy
pandas
streamlit

🧮 Simulation Methodology

The application uses simplified mathematical models to demonstrate the potential performance of the proposed rejuvenation technologies.

1. Cleaning Bot Simulation

Solar energy availability is estimated as:

text
Energy = Solar Panel Power × Peak Sun Hours × Efficiency


Daily operating time:

text
Runtime = min(Energy / Power Consumption, 10 hours)


Cleaning coverage:

text
Fleet Coverage = Area Covered per Bot × Number of Bots


Debris stock is updated daily based on removal capacity and weed regrowth.

2. Biological Purification Simulation

The reduction in organic pollutants and nutrients is represented using a first-order decay model:

text
C(t) = C₀ × e^(-kt)


Where:

C(t) = Pollutant concentration at time t.
C₀ = Initial pollutant concentration.
k = Effective treatment rate constant.
t = Treatment duration in days.

Temperature correction:

text
k(T) = k(20) × 1.06^(T - 20)


The effective treatment rate depends on FTW coverage and MBBR carrier fill.

3. IoT Anomaly Detection

The monitoring module generates simulated sensor readings and identifies suspicious events when any of the following conditions occur:

pH falls below or exceeds the configured acceptable range.
Turbidity exceeds the configured threshold.
TDS exceeds the configured threshold.

An event is flagged when the violation persists for the configured minimum number of consecutive readings.

⚠️ Important Assumptions and Limitations

This project is currently a conceptual prototype and simulation framework, not a field-validated water treatment system.

Lake areas and coordinates are approximate.
Cleaning bot performance is based on configurable assumptions.
Solar efficiency, path efficiency, and conveyor fill factors are assumed.
FTW and MBBR treatment rate constants are illustrative and require pilot-study calibration.
Water quality readings are simulated rather than collected from physical sensors.
Anomaly detection identifies threshold violations; it does not independently confirm illegal dumping.
Actual treatment performance depends on hydraulic conditions, pollutant composition, seasonal variation, and biological activity.

Field implementation requires environmental assessment, engineering validation, laboratory testing, and regulatory approval.

🚀 Future Enhancements

Potential improvements include:

Integration of real-time IoT sensors using MQTT or HTTP.
Live water quality monitoring through cloud databases.
GPS-based tracking of cleaning robots.
Solar-powered autonomous cleaning bot prototypes.
Machine learning-based pollution prediction and anomaly detection.
GIS integration using surveyed lake boundaries.
Integration of rainfall and seasonal water-level data.
Real-time notifications for pollution alerts.
Before-and-after water quality analysis.
Deployment as a cloud-hosted environmental monitoring platform.
🌍 Expected Impact

The proposed framework aims to contribute to:

Cleaner urban lakes and reduced floating waste.
Improved water quality through biological treatment.
Early identification of abnormal wastewater discharge.
Reduced dependence on manual surface-cleaning operations.
Data-driven environmental planning and decision-making.
Long-term restoration and sustainable management of Coimbatore's water bodies.
🤝 Contributions

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

Fork the repository.
Create a new feature branch.
Commit your changes.
Submit a pull request.
📄 License

This project can be distributed under the MIT License. Add a LICENSE file to the repository if you choose to release it under that license.

💧 Vision

Clean → Purify → Monitor → Sustain

Building a smarter, cleaner, and more sustainable future for Coimbatore's urban water bodies through the integration of automation, biological treatment, and intelligent environmental monitoring.