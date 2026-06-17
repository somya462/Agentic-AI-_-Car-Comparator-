import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import json
import os
import time
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


st.set_page_config(page_title=" Car Comparator", layout="wide")


st.title(" Cars Comparator - Agentic AI ")
st.markdown("Compare cars, explore insights, get recommendations, estimate ownership & resale value, or chat with the AI assistant ")


st.sidebar.title(" Navigation")
page = st.sidebar.radio(
    "Choose Mode",
    [
        "Car Comparator",
        "Chatbot Assistant",
        "Recommendation Engine ",
        "Ownership Cost Calculator ",
        "Resale Value Predictor "
    ]
)


vehicle_data = {
    "Maruti Swift": {"Price (₹ Lakh)": 6.5, "Mileage (km/l)": 22.0, "Engine (cc)": 1197, "Power (bhp)": 88, "Fuel Type": "Petrol"},
    "Hyundai i20": {"Price (₹ Lakh)": 8.0, "Mileage (km/l)": 20.5, "Engine (cc)": 1197, "Power (bhp)": 83, "Fuel Type": "Petrol"},
    "Baleno": {"Price (₹ Lakh)": 8.2, "Mileage (km/l)": 22.3, "Engine (cc)": 1197, "Power (bhp)": 89, "Fuel Type": "Petrol"},
    "Tata Altroz": {"Price (₹ Lakh)": 7.2, "Mileage (km/l)": 19.0, "Engine (cc)": 1199, "Power (bhp)": 86, "Fuel Type": "Petrol"},
    "Honda Jazz": {"Price (₹ Lakh)": 8.5, "Mileage (km/l)": 21.0, "Engine (cc)": 1199, "Power (bhp)": 90, "Fuel Type": "Petrol"},
    "Toyota Glanza": {"Price (₹ Lakh)": 8.0, "Mileage (km/l)": 21.5, "Engine (cc)": 1197, "Power (bhp)": 88, "Fuel Type": "Petrol"},

    "Honda City": {"Price (₹ Lakh)": 12.5, "Mileage (km/l)": 17.8, "Engine (cc)": 1498, "Power (bhp)": 119, "Fuel Type": "Petrol"},
    "Hyundai Verna": {"Price (₹ Lakh)": 13.0, "Mileage (km/l)": 18.0, "Engine (cc)": 1497, "Power (bhp)": 115, "Fuel Type": "Petrol"},
    "Skoda Slavia": {"Price (₹ Lakh)": 12.8, "Mileage (km/l)": 19.5, "Engine (cc)": 999, "Power (bhp)": 113, "Fuel Type": "Petrol"},
    "Maruti Ciaz": {"Price (₹ Lakh)": 9.5, "Mileage (km/l)": 20.0, "Engine (cc)": 1462, "Power (bhp)": 105, "Fuel Type": "Petrol"},
    "Toyota Yaris": {"Price (₹ Lakh)": 9.9, "Mileage (km/l)": 18.2, "Engine (cc)": 1496, "Power (bhp)": 106, "Fuel Type": "Petrol"},

    "Tata Nexon": {"Price (₹ Lakh)": 9.0, "Mileage (km/l)": 17.0, "Engine (cc)": 1497, "Power (bhp)": 113, "Fuel Type": "Petrol"},
    "Hyundai Venue": {"Price (₹ Lakh)": 10.0, "Mileage (km/l)": 18.5, "Engine (cc)": 1197, "Power (bhp)": 82, "Fuel Type": "Petrol"},
    "Kia Sonet": {"Price (₹ Lakh)": 9.8, "Mileage (km/l)": 18.4, "Engine (cc)": 1197, "Power (bhp)": 83, "Fuel Type": "Petrol"},
    "Maruti Brezza": {"Price (₹ Lakh)": 9.6, "Mileage (km/l)": 20.0, "Engine (cc)": 1462, "Power (bhp)": 103, "Fuel Type": "Petrol"},
    "Renault Kiger": {"Price (₹ Lakh)": 7.0, "Mileage (km/l)": 20.0, "Engine (cc)": 999, "Power (bhp)": 72, "Fuel Type": "Petrol"},
    "Nissan Magnite": {"Price (₹ Lakh)": 7.5, "Mileage (km/l)": 20.5, "Engine (cc)": 999, "Power (bhp)": 100, "Fuel Type": "Petrol"},

    "Hyundai Creta": {"Price (₹ Lakh)": 11.0, "Mileage (km/l)": 17.1, "Engine (cc)": 1497, "Power (bhp)": 115, "Fuel Type": "Petrol"},
    "Kia Seltos": {"Price (₹ Lakh)": 12.0, "Mileage (km/l)": 16.8, "Engine (cc)": 1497, "Power (bhp)": 113, "Fuel Type": "Petrol"},
    "Tata Harrier": {"Price (₹ Lakh)": 15.5, "Mileage (km/l)": 14.6, "Engine (cc)": 1956, "Power (bhp)": 168, "Fuel Type": "Diesel"},
    "Mahindra XUV700": {"Price (₹ Lakh)": 13.5, "Mileage (km/l)": 16.0, "Engine (cc)": 1997, "Power (bhp)": 182, "Fuel Type": "Petrol"},
    "MG Hector": {"Price (₹ Lakh)": 14.0, "Mileage (km/l)": 15.5, "Engine (cc)": 1451, "Power (bhp)": 141, "Fuel Type": "Petrol"},

    "Tata Nexon EV": {"Price (₹ Lakh)": 15.0, "Mileage (km/l)": 0, "Engine (cc)": 0, "Power (bhp)": 127, "Fuel Type": "Electric"},
    "MG ZS EV": {"Price (₹ Lakh)": 22.0, "Mileage (km/l)": 0, "Engine (cc)": 0, "Power (bhp)": 174, "Fuel Type": "Electric"},
    "Hyundai Kona EV": {"Price (₹ Lakh)": 23.8, "Mileage (km/l)": 0, "Engine (cc)": 0, "Power (bhp)": 136, "Fuel Type": "Electric"},
    "Tata Tigor EV": {"Price (₹ Lakh)": 12.0, "Mileage (km/l)": 0, "Engine (cc)": 0, "Power (bhp)": 40, "Fuel Type": "Electric"},
    "Mercedes EQC": {"Price (₹ Lakh)": 99.0, "Mileage (km/l)": 0, "Engine (cc)": 0, "Power (bhp)": 408, "Fuel Type": "Electric"},
    "Audi e-tron": {"Price (₹ Lakh)": 106.0, "Mileage (km/l)": 0, "Engine (cc)": 0, "Power (bhp)": 355, "Fuel Type": "Electric"},

    "Mercedes C-Class": {"Price (₹ Lakh)": 46.0, "Mileage (km/l)": 13.0, "Engine (cc)": 1496, "Power (bhp)": 190, "Fuel Type": "Petrol"},
    "BMW 3 Series": {"Price (₹ Lakh)": 44.0, "Mileage (km/l)": 14.0, "Engine (cc)": 1998, "Power (bhp)": 184, "Fuel Type": "Petrol"},
    "Audi A4": {"Price (₹ Lakh)": 42.0, "Mileage (km/l)": 14.5, "Engine (cc)": 1984, "Power (bhp)": 201, "Fuel Type": "Petrol"},
    "Jaguar XE": {"Price (₹ Lakh)": 48.0, "Mileage (km/l)": 12.0, "Engine (cc)": 1999, "Power (bhp)": 250, "Fuel Type": "Petrol"},

    "Porsche 911": {"Price (₹ Lakh)": 200.0, "Mileage (km/l)": 8.0, "Engine (cc)": 2981, "Power (bhp)": 443, "Fuel Type": "Petrol"},
    "Audi R8": {"Price (₹ Lakh)": 220.0, "Mileage (km/l)": 7.5, "Engine (cc)": 5204, "Power (bhp)": 562, "Fuel Type": "Petrol"},
    "BMW M4": {"Price (₹ Lakh)": 150.0, "Mileage (km/l)": 8.5, "Engine (cc)": 2993, "Power (bhp)": 473, "Fuel Type": "Petrol"},
    "Mercedes AMG GT": {"Price (₹ Lakh)": 250.0, "Mileage (km/l)": 7.0, "Engine (cc)": 3982, "Power (bhp)": 557, "Fuel Type": "Petrol"}
}


if page == "Car Comparator":

    st.header("Car Comparison")

    col1, col2 = st.columns(2)
    with col1:
        vehicle1 = st.selectbox("Select First Vehicle", list(vehicle_data.keys()), key="comp_v1")
    with col2:
        vehicle2 = st.selectbox("Select Second Vehicle", list(vehicle_data.keys()), key="comp_v2")

    if st.button("Compare cars", key="compare_btn"):

        v1 = vehicle_data[vehicle1]
        v2 = vehicle_data[vehicle2]

        
        st.subheader(f" Comparison: {vehicle1} vs {vehicle2}")
        comparison_table = "| Specification | " + vehicle1 + " | " + vehicle2 + " |\n"
        comparison_table += "|:--|:--:|:--:|\n"
        for spec in v1.keys():
            comparison_table += f"| {spec} | {v1[spec]} | {v2[spec]} |\n"
        st.markdown(comparison_table)

        
        if v1["Mileage (km/l)"] > v2["Mileage (km/l)"]:
            st.success(f" {vehicle1} has better mileage!")
        elif v1["Mileage (km/l)"] < v2["Mileage (km/l)"]:
            st.success(f" {vehicle2} has better mileage!")
        else:
            st.info(" Both cars have similar mileage!")

        
        st.subheader(" Performance Comparison Chart")
        df = pd.DataFrame({
            'Specification': ["Price (₹ Lakh)", "Mileage (km/l)", "Engine (cc)", "Power (bhp)"],
            vehicle1: [v1["Price (₹ Lakh)"], v1["Mileage (km/l)"], v1["Engine (cc)"], v1["Power (bhp)"]],
            vehicle2: [v2["Price (₹ Lakh)"], v2["Mileage (km/l)"], v2["Engine (cc)"], v2["Power (bhp)"]]
        }).set_index('Specification')
        st.bar_chart(df)

        
        st.subheader(" Radar Chart: Overall Performance")
        categories = ["Price", "Mileage", "Engine", "Power"]
        v1_values = [v1["Price (₹ Lakh)"], v1["Mileage (km/l)"], v1["Engine (cc)"]/100, v1["Power (bhp)"]/2]
        v2_values = [v2["Price (₹ Lakh)"], v2["Mileage (km/l)"], v2["Engine (cc)"]/100, v2["Power (bhp)"]/2]
        N = len(categories)
        angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
        v1_values += v1_values[:1]
        v2_values += v2_values[:1]
        angles += angles[:1]

        fig, ax = plt.subplots(figsize=(5,5), subplot_kw=dict(polar=True))
        ax.fill(angles, v1_values, alpha=0.25, label=vehicle1)
        ax.fill(angles, v2_values, alpha=0.25, label=vehicle2)
        ax.plot(angles, v1_values, linewidth=2)
        ax.plot(angles, v2_values, linewidth=2)
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories)
        ax.legend(loc='upper right', bbox_to_anchor=(1.2, 1.1))
        st.pyplot(fig)

        
        st.subheader(" Power Gauge")

        def draw_gauge(power, label, color):
            fig, ax = plt.subplots(figsize=(4, 2.5), subplot_kw={'projection': 'polar'})
            ax.set_theta_offset(np.pi / 2)
            ax.set_theta_direction(-1)
            max_power = 600
            theta = np.linspace(0, np.pi, 100)
            zone_colors = (
                ["#4caf50"] * 30 +
                ["#ffc107"] * 40 +
                ["#f44336"] * 30
            )
            ax.bar(theta, [1] * len(theta), width=np.pi/100, color=zone_colors, alpha=0.4)
            angle = (power / max_power) * np.pi
            ax.plot([angle, angle], [0, 1], linewidth=3, color=color)
            ax.scatter(angle, 1, color=color, s=50)
            ax.set_axis_off()
            ax.set_title(f"{label} — {power} bhp", fontsize=12)
            return fig

        colA, colB = st.columns(2)
        with colA:
            st.pyplot(draw_gauge(v1["Power (bhp)"], vehicle1, "blue"))
        with colB:
            st.pyplot(draw_gauge(v2["Power (bhp)"], vehicle2, "red"))

        
        st.subheader(" Value for Money: Power-to-Price Ratio")
        v1_ratio = v1["Power (bhp)"] / v1["Price (₹ Lakh)"]
        v2_ratio = v2["Power (bhp)"] / v2["Price (₹ Lakh)"]
        ratio_df = pd.DataFrame({
            "Vehicle": [vehicle1, vehicle2],
            "BHP per ₹ Lakh": [v1_ratio, v2_ratio]
        }).set_index("Vehicle")
        st.bar_chart(ratio_df)

        
        st.subheader(" Quick Recommendation ")
        def quick_score(specs):
            return (
                specs["Power (bhp)"] * 0.3 +
                specs["Mileage (km/l)"] * 0.3 +
                (specs["Engine (cc)"] / 10) * 0.1 -
                specs["Price (₹ Lakh)"] * 0.05
            )
        q1 = quick_score(v1)
        q2 = quick_score(v2)
        if q1 == q2:
            st.info("Both cars are similarly matched for a balanced buyer.")
        else:
            recommended = vehicle1 if q1 > q2 else vehicle2
            st.info(f"For a balanced buyer, **{recommended}** is the better match based on quick scoring.")

        
        st.subheader(" Overall Performance Score (0–100)")
        def performance_score(specs):
            score = (
                (specs["Power (bhp)"] / 600) * 40 +
                (specs["Engine (cc)"] / 4000) * 25 +
                (specs["Mileage (km/l)"] / 30) * 20 +
                ((50 - specs["Price (₹ Lakh)"]) / 50) * 15
            )
            return max(0, min(score, 100))

        v1_score = performance_score(v1)
        v2_score = performance_score(v2)

        radar_labels = ["Score"]
        angles_rad = np.linspace(0, 2*np.pi, len(radar_labels), endpoint=False).tolist()
        angles_rad += angles_rad[:1]

        v1_plot = [v1_score] + [v1_score]
        v2_plot = [v2_score] + [v2_score]

        fig_radar, ax_radar = plt.subplots(figsize=(5,5), subplot_kw=dict(polar=True))
        ax_radar.plot(angles_rad, v1_plot, label=f"{vehicle1}: {round(v1_score,1)}", linewidth=2)
        ax_radar.fill(angles_rad, v1_plot, alpha=0.25)
        ax_radar.plot(angles_rad, v2_plot, label=f"{vehicle2}: {round(v2_score,1)}", linewidth=2)
        ax_radar.fill(angles_rad, v2_plot, alpha=0.25)
        ax_radar.set_xticks(angles_rad[:-1])
        ax_radar.set_xticklabels(radar_labels)
        ax_radar.legend(loc="upper right", bbox_to_anchor=(1.3, 1.15))
        st.pyplot(fig_radar)

       
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=letter)
        width, height = letter

        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 50, "Car Comparison Report")

        
        c.setFont("Helvetica", 12)
        c.drawString(50, height - 80, f"Comparison: {vehicle1} vs {vehicle2}")

        
        y = height - 110
        c.setFont("Helvetica", 10)
        for spec in v1.keys():
            left_text = f"{spec}: {vehicle1} = {v1[spec]}"
            right_text = f"{vehicle2} = {v2[spec]}"
            c.drawString(50, y, left_text)
            c.drawString(320, y, right_text)
            y -= 16
            if y < 80:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 10)

        
        y -= 10
        c.setFont("Helvetica-Bold", 11)
        c.drawString(50, y, f"Performance Score - {vehicle1}: {round(v1_score,1)}")
        y -= 16
        c.drawString(50, y, f"Performance Score - {vehicle2}: {round(v2_score,1)}")

        c.showPage()
        c.save()
        buffer.seek(0)

        
        st.download_button(
            label=" Download Comparison PDF",
            data=buffer,
            file_name=f"{vehicle1}_vs_{vehicle2}_comparison.pdf",
            mime="application/pdf",
            key="download_pdf"
        )


elif page == "Recommendation Engine ":

    st.header(" Smart Car Recommendation Engine ")

    budget = st.slider("Your Budget (₹ Lakh)", 5, 250, 15)
    priority = st.selectbox("Your Priority", ["Balanced", "Power", "Mileage", "Value for Money"])
    fuel_pref = st.selectbox("Preferred Fuel Type", ["Any", "Petrol", "Diesel", "Electric"])

    recommendation_list = []

    for name, specs in vehicle_data.items():
        if specs["Price (₹ Lakh)"] > budget:
            continue
        if fuel_pref != "Any" and specs["Fuel Type"] != fuel_pref:
            continue

        power = specs["Power (bhp)"]
        mileage = specs["Mileage (km/l)"]
        price = specs["Price (₹ Lakh)"]
        engine = specs["Engine (cc)"]

        if priority == "Power":
            score = (power * 0.5) + (engine * 0.2) - (price * 0.1)
        elif priority == "Mileage":
            score = (mileage * 0.5) - (price * 0.1) + (power * 0.1)
        elif priority == "Value for Money":
            score = (power / price) * 50
        else:  # Balanced
            score = (power * 0.3) + (mileage * 0.3) + (engine * 0.1) - (price * 0.05)

        recommendation_list.append((name, score, specs))

    recommendation_list.sort(key=lambda x: x[1], reverse=True)

    st.write("### Top Recommended Cars for You:")

    if len(recommendation_list) == 0:
        st.warning("No cars found under your selected filters.")
    else:
        for i, (name, score, specs) in enumerate(recommendation_list[:8], start=1):
            st.markdown(f"""
            **{i}. {name}**  
            - Power: {specs['Power (bhp)']} bhp  
            - Mileage: {specs['Mileage (km/l)']} km/l  
            - Engine: {specs['Engine (cc)']} cc  
            - Price: ₹ {specs['Price (₹ Lakh)']} Lakh  
            - **Match Score:** `{round(score, 2)}`  
            """)

    

elif page == "Ownership Cost Calculator ":

    st.header(" Total Ownership Cost Calculator")
    st.markdown("Estimate 5-year ownership cost including fuel, maintenance, insurance, and depreciation.")

    vehicle = st.selectbox("Select Vehicle", list(vehicle_data.keys()), key="tco_select")
    specs = vehicle_data[vehicle]

    col1, col2 = st.columns(2)
    with col1:
        daily_km = st.slider("Daily Driving (km)", 5, 200, 30)
        fuel_price = st.number_input("Fuel Price (₹ / Litre)", 50, 200, 105)
        insurance_yearly = st.number_input("Yearly Insurance Cost (₹)", 2000, 50000, 15000)
    with col2:
        service_cost = st.number_input("Yearly Service Cost (₹)", 1000, 50000, 8000)
        depreciation_rate = st.slider("Depreciation Rate per Year (%)", 5, 25, 12)

    mileage = specs["Mileage (km/l)"]
    price = specs["Price (₹ Lakh)"] * 100000  # convert to ₹

    if mileage == 0:
        st.info("This is an Electric Vehicle  — no fuel cost applies.")
        fuel_yearly = 0
    else:
        fuel_cost_per_km = fuel_price / mileage
        fuel_daily = fuel_cost_per_km * daily_km
        fuel_yearly = fuel_daily * 365

    
    value_list = []
    current_value = price
    for year in range(5):
        current_value -= current_value * (depreciation_rate / 100)
        value_list.append(current_value)

    depreciation_5yr = price - value_list[-1]
    total_fuel_5yr = fuel_yearly * 5
    total_service_5yr = service_cost * 5
    total_insurance_5yr = insurance_yearly * 5

    total_cost = total_fuel_5yr + total_service_5yr + total_insurance_5yr + depreciation_5yr

    st.subheader(f" 5-Year Ownership Summary for **{vehicle}**")
    st.markdown(f"""
    ###  Cost Breakdown

    - **Fuel Cost (5 Years):** ₹ {total_fuel_5yr:,.0f}  
    - **Maintenance (5 Years):** ₹ {total_service_5yr:,.0f}  
    - **Insurance (5 Years):** ₹ {total_insurance_5yr:,.0f}  
    - **Depreciation:** ₹ {depreciation_5yr:,.0f}  

    ---
    ###  **Total Ownership Cost (5 Years): ₹ {total_cost:,.0f}**
    """)

    cost_df = pd.DataFrame({
        "Category": ["Fuel", "Service", "Insurance", "Depreciation"],
        "Cost (₹)": [total_fuel_5yr, total_service_5yr, total_insurance_5yr, depreciation_5yr]
    }).set_index("Category")

    st.subheader(" Ownership Cost Distribution")
    st.bar_chart(cost_df)

    st.subheader(" Compare Ownership Cost Between Two Vehicles")

    colA, colB = st.columns(2)
    with colA:
        v1 = st.selectbox("Vehicle 1", list(vehicle_data.keys()), key="tco_comp_1")
    with colB:
        v2 = st.selectbox("Vehicle 2", list(vehicle_data.keys()), key="tco_comp_2")

    def calculate_tco(name, daily_km_local, fuel_price_local, service_cost_local, insurance_yearly_local, depreciation_rate_local):
        sp = vehicle_data[name]
        mil = sp["Mileage (km/l)"]
        price_val = sp["Price (₹ Lakh)"] * 100000

        if mil == 0:
            fuel5 = 0
        else:
            fuel5 = (fuel_price_local / mil) * daily_km_local * 365 * 5

        val = price_val
        for _ in range(5):
            val -= val * (depreciation_rate_local / 100)
        depreciation_amount = price_val - val

        return fuel5 + (service_cost_local * 5) + (insurance_yearly_local * 5) + depreciation_amount

    tco1 = calculate_tco(v1, daily_km, fuel_price, service_cost, insurance_yearly, depreciation_rate)
    tco2 = calculate_tco(v2, daily_km, fuel_price, service_cost, insurance_yearly, depreciation_rate)

    st.markdown(f"""
    ###  5-Year TCO Comparison

    | Vehicle | Total Cost (₹) |
    |---------|----------------|
    | **{v1}** | ₹ {tco1:,.0f} |
    | **{v2}** | ₹ {tco2:,.0f} |

    ###  More Cost-Effective:
    **{v1 if tco1 < tco2 else v2}**
    """)

    compare_df = pd.DataFrame({
        "Vehicle": [v1, v2],
        "5-Year TCO (₹)": [tco1, tco2]
    }).set_index("Vehicle")

    st.bar_chart(compare_df)


elif page == "Resale Value Predictor ":

    st.header("Resale Value Predictor (5-Year Estimation)")
    selected_car = st.selectbox("Select Vehicle", list(vehicle_data.keys()), key="resale_select")
    specs = vehicle_data[selected_car]

    price = specs["Price (₹ Lakh)"] * 100000  # to ₹
    engine = specs["Engine (cc)"]
    power = specs["Power (bhp)"]

    base_rate = st.slider("Base Depreciation (%) per year", 5, 20, 12)
    engine_factor = (engine / 2000) * 0.5
    power_factor = (power / 200) * 0.3

    final_rate = base_rate + engine_factor - power_factor

    st.markdown(f"###  Adjusted Depreciation Rate: **{final_rate:.2f}% per year**")

    resale_value = price
    values = []
    for year in range(5):
        resale_value -= resale_value * (final_rate / 100)
        values.append(resale_value)

    resale_after_5 = values[-1]

    st.subheader(f" Estimated Resale Value After 5 Years: **₹ {resale_after_5:,.0f}**")

    fig, ax = plt.subplots(figsize=(7,4))
    ax.plot(range(1,6), values, marker='o')
    ax.set_title(f"Resale Value Depreciation — {selected_car}")
    ax.set_xlabel("Year")
    ax.set_ylabel("Estimated Value (₹)")
    ax.grid(True)
    st.pyplot(fig)

    st.info("""
    **Note:** This is a predicted value based on a simplified depreciation model.
    Real-world resale depends on brand, condition, mileage, region, and demand.
    """)


elif page == "Chatbot Assistant":

    st.header(" Vehicle Chatbot")
    DATA_FILE = "learned_questions.json"

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)

    with open(DATA_FILE, "r") as f:
        learned_questions = json.load(f)

    question_bank = {
       
        
        "hello": "Hello! How can I assist you with cars today?",
        "hi": "Hi there! Ask me anything about cars.",
        "hey": "Hey! What car-related information can I help you with?",
        "good morning": "Good morning! Ready to talk about cars?",
        "good evening": "Good evening! How can I help you choose the right car?",
        "who are you": "I am an AI chatbot designed to answer questions about cars.",
        "what can you do": "I can answer car-related questions, compare cars, explain specs, and much more.",
        "who created you": "I am a part of this Streamlit-based car comparison project.",
        "what is a car": "A car is a road vehicle designed for transport with four wheels and an internal combustion engine or electric motor.",
        "how do cars work": "Cars work by converting fuel or electricity into mechanical energy to move the wheels.",
        "what is horsepower": "Horsepower (bhp) measures engine power — higher horsepower means stronger performance.",
        "what is torque": "Torque is the rotational force of the engine, important for acceleration.",
        "what is mileage": "Mileage refers to how many kilometers a car can travel per liter of fuel.",
        "what is engine cc": "Engine CC stands for cubic capacity. Higher CC usually means more power.",
        "what is bhp": "BHP means Brake Horsepower — a measure of engine output.",
        "what is rpm": "RPM means revolutions per minute — how fast the engine is spinning.",
        "what is car transmission": "Transmission controls gear shifting. It decides how power transfers to wheels.",
        "what is suspension": "Suspension absorbs bumps and keeps the ride smooth.",
        "what is abs": "ABS means Anti-lock Braking System — prevents wheel lock-up during braking.",
        "what is airbag": "Airbags inflate during crashes to protect passengers.",
        "what is ground clearance": "Ground clearance is the distance between a car’s underside and the road.",
        "what is wheelbase": "Wheelbase is the distance between the front and rear axles.",
        "what is boot space": "Boot space is the luggage-carrying capacity of a car.",
        "what is a sedan": "A sedan is a car with three separate compartments — engine, cabin, and boot.",
        "what is a hatchback": "A hatchback has a small rear door and compact design.",
        "what is an suv": "SUV means Sport Utility Vehicle — bigger size, higher ground clearance.",
        "what is a crossover": "A crossover mixes SUV looks with car-like handling.",
        "what is a coupe": "A coupe is a sporty two-door car with a sloping roofline.",
        "what is a convertible": "A convertible car has a roof that can fold or retract.",
        "what is a luxury car": "Luxury cars offer premium features, high comfort, and advanced tech.",
        
        "which car is most powerful": "Supercars like Porsche 911, BMW M4, and Mercedes AMG GT are extremely powerful.",
        "what affects car acceleration": "Power, torque, transmission, and weight affect acceleration.",
        "what is turbocharger": "A turbocharger compresses air to boost engine power.",
        "what is supercharger": "A supercharger increases engine power using a pulley-driven compressor.",
        "what is naturally aspirated engine": "An engine without turbo or supercharger.",
        "what is top speed": "Top speed is the highest speed a car can reach.",
        "what is 0 to 100 time": "It measures how fast a car accelerates from 0 to 100 km/h.",
        "what makes a car fast": "High power, lightweight design, and efficient aerodynamics.",
        "what makes a car fuel efficient": "Good aerodynamics, lightweight engine, optimal gear ratios.",
        "what is drivetrain": "Drivetrain delivers power from the engine to the wheels.",
        "what is awd": "AWD means All-Wheel Drive — power is sent to all wheels.",
        "what is fwd": "FWD means Front-Wheel Drive — power goes to front wheels.",
        "what is rwd": "RWD means Rear-Wheel Drive — better handling and balance.",
        "is turbo better than normal engine": "Yes, turbo engines offer more power without increasing engine size.",
        "does engine size matter": "Bigger engines give more power but may reduce mileage.",
        "what is car tuning": "Car tuning enhances performance, sound, or appearance.",
        "what is sports mode": "Sports mode improves acceleration and throttle response.",
        
        "what is petrol car": "A petrol car uses gasoline for fuel.",
        "what is diesel car": "A diesel car uses diesel fuel and offers better torque.",
        "what is cng car": "CNG cars run on compressed natural gas — cheaper fuel.",
        "what is hybrid car": "Hybrid cars use a petrol engine + electric motor.",
        "what is electric car": "Electric cars run completely on battery power.",
        "which is better petrol or diesel": "Petrol = smoother drive; Diesel = better for long distances.",
        "which is better ev or petrol": "EVs cost less to run and eco-friendly; petrol cars are easier to refuel.",
        "do electric cars need servicing": "EVs require less maintenance because they have fewer moving parts.",
        "can electric cars travel long distances": "Yes, but range depends on battery size.",
        "what is battery range": "Range tells how far an EV can drive on one charge.",
        "how long do ev batteries last": "EV batteries usually last 8–12 years.",
        "what is regen braking": "Regenerative braking charges the battery when slowing down.",
        "how to charge ev": "Use home chargers or public charging stations.",
        "which car is best": "It depends! Mileage, power, price, and features all matter.",
        "best mileage car": "Cars like Swift, Baleno, and i20 give great mileage.",
        "best car under 10 lakh": "Swift, Baleno, Altroz, and i20 are solid choices.",
        "best suv under 15 lakh": "Creta, Seltos, and Nexon are top picks.",
        "which car is safest": "Tata cars like Nexon and Harrier score high in safety.",
        "compare petrol and diesel car": "Diesel = better torque; Petrol = quieter and smoother.",
        "compare suv and sedan": "SUVs offer space; sedans offer comfort and stability.",
        "compare ev and hybrid": "EV = zero emission; Hybrid = good balance of efficiency.",
        "which car has low maintenance": "Maruti and Toyota cars typically have low maintenance.",
        "which car is best for family": "Creta, Nexon, and Brezza are great family cars.",
        "best hatchback car": "i20, Baleno, and Swift are top hatchbacks.",
        "best sedan car": "Honda City, Verna, and Slavia are excellent sedans.",
        "best performance car": "BMW M4, AMG GT, Porsche 911 deliver extreme performance.",
        "best luxury car": "Mercedes C-Class, BMW 3 Series, and Audi A4 are premium choices.",
        
        "how to improve car mileage": "Maintain tyre pressure, avoid rapid acceleration, do timely service.",
        "when to service a car": "Every 10,000 km or once a year.",
        "why car engine heats up": "Low coolant, bad radiator, or faulty thermostat.",
        "what is car insurance": "Insurance covers damage or loss to your car.",
        "what are car sensors": "Sensors detect speed, fuel, temperature, oxygen level, etc.",
        "what is traction control": "Prevents wheel spin during acceleration.",
        "what is esp": "Electronic Stability Program prevents skidding.",
        "what is hill assist": "Helps car start on slopes without rolling backward.",
        "what is cruise control": "Maintains constant speed without pressing accelerator.",
        "what is auto hold": "Automatically keeps brakes engaged at stops.",
        "why mileage decreases": "Bad driving habits, low tyre pressure, engine problems.",
        "why engine vibrates": "Faulty spark plug, bad mount, or poor tuning.",
        "why brakes make noise": "Worn brake pads or dust accumulation.",
        "why steering feels hard": "Low power steering fluid or pump issue.",
        
        "which car should i buy": "Tell me your budget and needs — mileage, power, family use, etc.",
        "is automatic better than manual": "Automatic is easier to drive; manual gives more control.",
        "is used car good": "Yes, if properly inspected with service history.",
        "what to check when buying a car": "Engine, mileage, accident history, tyres, brakes.",
        "best car for beginners": "Swift, Baleno, and i20 are easy to drive.",
        "best car for long drives": "Creta, Seltos, Harrier offer comfort and stability.",
        "best car for city driving": "Swift, Baleno, i20 — compact and fuel efficient.",
        "best budget car": "Maruti Alto, Swift, and Tata Tiago are affordable.",
        "is sunroof useful": "It’s more of a luxury feature, not essential.",
        "is automatic expensive to maintain": "Slightly more than manual, depending on gearbox type.",
        "which engine lasts longer": "Diesel engines last long but cost more to maintain.",
        "what is resale value": "How much your car will be worth after a few years.",
        
        "what is infotainment system": "It’s the touchscreen system for navigation, music, connectivity.",
        "what is android auto": "Android app integration for car infotainment.",
        "what is apple carplay": "Apple iPhone integration for car infotainment.",
        "what is ventilated seats": "Seats with cooling fans for better comfort.",
        "what is head up display": "HUD projects speed/navigation onto the windshield.",
        "what is 360 camera": "Provides a bird’s-eye view for parking.",
        "what is parking assist": "Helps guide the car into parking spots.",
        "what is lane assist": "Keeps the car centered in its lane.",
        "what is blind spot monitor": "Warns about vehicles in blind spots.",
        "what is wireless charging": "Lets you charge phone without cables.",
        "what is ambient lighting": "Soft interior lighting for premium feel.",
        "what is automatic climate control": "Maintains cabin temperature automatically.",
        "what is ebd": "Electronic Brakeforce Distribution — improves braking.",
        "what is hill descent control": "Controls speed while going downhill.",
        "what is paddle shifters": "Allows manual gear control in automatic cars.",
        
        "what is car depreciation": "The decrease in a car’s value over time.",
        "why car loses value": "Age, mileage, condition, brand reputation.",
        "which car has best resale value": "Toyota, Maruti, and Hyundai cars retain value well.",
        "what increases car value": "Good condition, low mileage, service history.",
        "how much is car maintenance": "Depends on brand — Maruti lowest, German brands highest.",
        "why insurance is important": "Covers damage, accidents, and emergencies.",
        
        "how long does ev charge": "Fast charging takes 30–60 minutes; home charging takes 6–8 hours.",
        "are electric cars safe": "Yes, they follow strict safety standards.",
        "can ev battery be replaced": "Yes, but it’s expensive.",
        "do evs work in rain": "Yes, EVs are safe to drive in rain.",
        "is ev cheaper to run": "Yes, electricity costs much less than petrol.",
        "do evs have engines": "No, EVs use electric motors.",
        "does ev need oil change": "No, EVs do not need engine oil.",
        
        "fastest car in the world": "The Bugatti Chiron Super Sport and Koenigsegg Jesko are among the fastest.",
        "most expensive car": "Cars like Rolls Royce Sweptail and Bugatti La Voiture Noire are extremely expensive.",
        "best sports car": "Porsche 911, BMW M4, and AMG GT are loved worldwide.",
        "best car brand": "Depends on preference: Toyota=Reliable, BMW=Performance, Mercedes=Luxury.",
        "best car for racing": "Cars with high power, low weight, and rear-wheel drive.",
        "what is drift car": "A car set up for sliding and drifting on corners.",
        "what is sleeper car": "A stock-looking car with high hidden performance.",
        "what is muscle car": "High-power American cars like Mustang & Camaro.",
        "what is supercar": "Extremely fast, powerful, and expensive sports cars.",
        "what is hypercar": "Top-tier performance cars, faster than supercars.",
        
        "why car not starting": "Possible issues: battery, fuel pump, starter motor.",
        "why car shaking": "Wheel alignment, engine mounts, or tyres.",
        "why car making noise": "Loose components, engine issues, or exhaust leak.",
        "why mileage low": "Aggressive driving, clogged filters, low tyre pressure.",
        "why car overheating": "Coolant leak, faulty radiator, thermostat issue.",
        "why brakes squeaking": "Worn brake pads or dust.",
        "why ac not cooling": "Low refrigerant or clogged condenser.",
        "why steering loose": "Suspension or steering rack issue.",
        "why smoke from exhaust": "Black = rich fuel, Blue = oil burn, White = coolant leak.",
        
        "how to park a car": "Use mirrors, go slow, turn the wheel gradually.",
        "how to parallel park": "Align, reverse slowly, turn sharply, adjust.",
        "how to drive manual car": "Clutch + gear shifting + smooth acceleration.",
        "how to drive automatic car": "Just use brake, accelerator; car shifts gears.",
        "is driving difficult": "No, with practice it becomes easy.",
        "how to brake properly": "Press gradually; avoid sudden braking unless needed.",
        
        "is car modification legal": "Some mods are legal; loud exhausts & extreme changes may be illegal.",
        "what is remapping": "Adjusting ECU to improve performance.",
        "what is cold air intake": "Increases airflow for better performance.",
        "what is body kit": "Exterior upgrade for better looks or aerodynamics.",
        "what is alloy wheel": "Lightweight metal wheels improving style and handling.",
        "can i add turbo": "Yes, but requires engine upgrades and tuning.",
        
        "how many types of cars": "Hatchback, sedan, suv, crossover, coupe, convertible, luxury, electric.",
        "which car lasts longest": "Toyota and Honda cars are known for long life.",
        "is sunroof safe": "Yes, but avoid standing or poking head outside.",
        "does turbo reduce mileage": "Yes slightly, due to higher air-fuel mix.",
        "why diesel louder": "Diesel combustion causes more vibration.",
        "is diesel good for short trips": "No, petrol is better.",
        "is petrol good for highway": "Yes, especially turbo-petrol.",
        "how to increase power": "Tune ECU, add turbo, upgrade exhaust.",
        "how to reduce fuel expense": "Drive smooth, maintain tyre pressure.",
        "best 7 seater car": "XUV700, Innova Crysta, and Safari.",
        "best compact suv": "Nexon, Venue, Sonet.",
        "best budget hatchback": "Swift, Tiago, Alto.",
        "best car with safety": "Nexon, Harrier, XUV700.",
        "best handling car": "BMW 3 Series and Mini Cooper.",
        "best mileage petrol car": "Swift, WagonR, Baleno.",
        "best mileage diesel car": "Hyundai i20 Diesel, Honda Amaze Diesel.",
        "best electric car": "Tata Nexon EV, MG ZS EV.",
        "is ev worth it": "Yes if your daily running is high.",
        "does cold weather affect ev": "Yes, it reduces battery performance.",
        "does hot weather affect ev": "Extreme heat can degrade batteries.",
        "what is car warranty": "Free repairs for set years or km.",
        "what is extended warranty": "Extra protection beyond standard warranty.",
        "what is engine oil": "Lubricates engine parts to reduce wear.",
        "how often to change oil": "Every 10,000 km or annually.",
        "what is coolant": "Liquid that keeps engine temperature regulated.",
        "why coolant important": "Prevents overheating.",
        "what is spark plug": "Ignites fuel in petrol engines.",
        "what is catalytic converter": "Reduces harmful exhaust gases.",
        "what is exhaust system": "Expels gases from engine out of the car.",
        "what is tyre rotation": "Switching tyre positions to reduce wear.",
        "what is alignment": "Adjusting wheel angles for proper movement.",
        "what is balancing": "Ensuring tires rotate evenly.",
        "which car best for hills": "Diesel SUVs like Scorpio, Harrier, Safari.",
        "best car for beginners": "Swift, Baleno, i20.",
        "best car for comfort": "City, Verna, C-Class.",
        "best car for mileage": "Baleno, Swift, WagonR.",
        "what is 4x4": "Four-wheel drive for off-roading.",
        "what is adas": "Advanced Driver Assistance System for safety.",
        "is adas worth it": "Yes, it improves safety greatly.",
        "can car run without battery": "No, battery is necessary to start engine.",
        "can car run without coolant": "No, it will overheat.",
        "can car run without oil": "Engine will seize and get damaged.",
        "best car for long trips": "Innova, Safari, XUV700.",
        "best car for offroad": "Thar, Jimny, Fortuner.",
        "best small family car": "Swift, Baleno, Tiago.",
        "does turbo need special care": "Yes, cool down the engine before shutting off.",
        "is manual better for racing": "Yes, gives more control.",
        "is automatic reliable": "Modern automatics are very reliable.",
        "what is cvt": "Continuous Variable Transmission — smooth but not sporty.",
        "what is dct": "Dual Clutch Transmission — very fast gear shifts.",
        "what is torque converter": "Smooth automatic gearbox type.",
        "is dct good in traffic": "Not ideal — can heat up.",
        "is cvt good for highway": "Not the best; feels rubber-band effect.",
        "which car has best build quality": "Tata and Mahindra are known for strong build.",
        "which car is most selling": "Maruti Suzuki cars are top sellers.",
        "which car is best automatic": "i20, Baleno AMT, Venue DCT.",
        "best premium suv": "Harrier, Hector, Compass.",
        "best luxury suv": "Audi Q5, BMW X3, Mercedes GLC.",
        "best indian car brand": "Tata and Mahindra perform very well.",
        "why car battery dies": "Old age, lights left on, weak alternator.",
        "why tyre burst": "Overinflation, overheating, damaged roads.",
        "what is car detailing": "Deep cleaning and polishing.",
        "what is ceramic coating": "Protective paint coating.",
        "is ceramic coating worth it": "Yes, for long-term shine and protection.",
        "what is ppf": "Paint Protection Film — prevents scratches.",
        "which car best for women": "Baleno, Swift, i20, Nexon — easy to handle.",
        "best car for students": "Swift, Alto, Tiago.",
        "which car is most reliable": "Toyota cars are globally the most reliable.",
        "why diesel banned": "To reduce pollution in major cities.",
        "what is emission standard": "Rules controlling pollution from cars.",
        "what is bs6 engine": "India’s latest cleaner emission-compliant engine.",
        "what is adblue": "Fluid used in diesel cars to control pollution.",
        "why car jerks while driving": "Fuel issues, clogged injectors, or spark problems.",
        "why ac smells": "Bacteria in AC vents.",
        "how to clean car": "Wash body, vacuum inside, polish surfaces.",
        "how to protect car paint": "Use wax, ceramic coating, and proper washing.",
        "why car pulls to one side": "Wheel alignment issue.",
        "why fuel efficiency lower in city": "Traffic, braking, idling waste fuel.",
        "why car stalls": "Clutch-release timing or fuel supply issue.",
        "what is limp mode": "Engine protection mode with low power.",
        "what is immobilizer": "Anti-theft system preventing engine start.",
        "what is car facelift": "Minor update with design and feature upgrades.",
        "what is car generation": "Major redesign with new platform.",
        "why car expensive": "Features, brand value, engine tech, safety.",
        "which car is future ready": "Electric cars are considered future-ready.",
        "which car gives best comfort": "Sedans like Honda City, Verna, C-Class.",
        "best car interior": "Hyundai, Kia, and Mercedes provide premium interiors.",
        "best car infotainment": "MG, Kia, Hyundai offer excellent systems.",
        "what is tyre profile": "Sidewall height of the tyre.",
        "what is rim size": "Diameter of the wheel.",
        "why low profile tyres risky": "They cause harsher ride and easier damage.",
        "why suv popular": "High seating, safety, road presence.",
        "is sedan dying": "SUV demand is growing but sedans still offer comfort.",
        "is hatchback good": "Yes, best for city and budget buyers.",
        "best resale car": "Toyota Innova, Fortuner, Maruti cars.",
        "best automatic for beginners": "AMT cars like Swift AMT, Baleno AMT.",
        "why ev expensive": "Battery cost is high.",
        "is ev safe in accident": "Yes, EVs follow strict crash standards.",
        "is petrol car future": "Petrol may remain but EVs will dominate.",
        "which car cheap to maintain": "Maruti Suzuki and Tata cars.",
        "best turbo petrol car": "VW Group 1.0/1.5 TSI engines are great.",
        "why car shakes in idle": "Dirty injectors, bad spark plugs, engine mounts.",
        "why engine light on": "Possible sensor issue — requires scanning.",
        "why brake light ON": "Low brake fluid or sensor fault.",
        "what is obd": "On-board diagnostics — scan tool for car issues.",
        "why coolant dropping": "Leak in radiator or pipes.",
        "why white smoke": "Coolant leak — head gasket issue.",
        "why black smoke": "Car is burning extra fuel.",
        "why blue smoke": "Engine burning oil.",
        "best car engine": "Japanese engines are known for longevity.",
        "best car for comfort": "City, Verna, C-Class offer top comfort.",
        "best small suv": "Nexon, Venue, Brezza.",
        "best petrol suv": "Creta, Seltos, Grand Vitara.",
        "best electric suv": "Nexon EV, ZS EV.",
        "which car has best features": "Kia and Hyundai cars offer feature-rich models.",
        "best family 7 seater": "Innova Crysta, Carens, Ertiga.",
        "best offroad car": "Thar, Jimny, Fortuner.",
        "best sedan under 20 lakh": "Honda City, Skoda Slavia, Hyundai Verna.",
        "best hatchback under 10 lakh": "i20, Baleno, Swift.",
    }

    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "pending_question" not in st.session_state:
        st.session_state.pending_question = None

    user_input = st.chat_input("Ask something about vehicles...")

    if user_input:
        user_norm = user_input.lower().strip()
        st.session_state.messages.append({"role": "user", "content": user_input})

        
        if st.session_state.pending_question:
            learned_questions[st.session_state.pending_question] = user_input
            with open(DATA_FILE, "w") as f:
                json.dump(learned_questions, f, indent=4)
            answer = "Thanks! I've learned this answer for the future "
            st.balloons()
            st.session_state.pending_question = None
        else:
            answer = question_bank.get(user_norm) or learned_questions.get(user_norm)
            if not answer:
                st.warning("I don't know this yet. Please teach me!")
                st.session_state.pending_question = user_norm
                answer = "Enter the correct answer below."

        st.session_state.messages.append({"role": "ai", "content": answer})

    
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
