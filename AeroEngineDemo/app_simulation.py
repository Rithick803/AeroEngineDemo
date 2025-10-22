# --- SIMULATED ENTERPRISE RESOURCE PLANNING (ERP) DATABASE ---
# This dictionary represents the full metadata that the AI system must retrieve
# based on its visual identification (the 'Predicted Part/Item').
ERP_METADATA_DATABASE = {
    # Key: The Category Name predicted by the AI

    # 0. T-shirt/top -> Engine Casing
    'T-shirt/top': {'Part ID': 'AE-C100', 'Category': 'Engine Casing',
                    'Description': 'Outer turbine housing assembly, High-temperature alloy.',
                    'Location': 'Warehouse B, Rack 01A', 'Stock': 5,
                    'MRO_Instruction': 'Refer to Document HAL-MRO-402'},

    # 1. Trouser -> Actuator Assembly
    'Trouser': {'Part ID': 'AE-A250', 'Category': 'Actuator Assembly',
                'Description': 'Hydraulic Servo Actuator for thrust vectoring.', 'Location': 'Clean Room 3',
                'Stock': 12, 'MRO_Instruction': 'Requires specialist certification.'},

    # 2. Pullover -> Filter Element
    'Pullover': {'Part ID': 'IT-F800', 'Category': 'Filter Element',
                 'Description': 'High-efficiency oil filtration element.', 'Location': 'Warehouse B, Rack 12D',
                 'Stock': 80, 'MRO_Instruction': 'Standard replacement procedure.'},

    # 3. Dress -> Compressor Blade
    'Dress': {'Part ID': 'AE-B401', 'Category': 'Compressor Blade',
              'Description': 'Stage 3 Compressor Blade, Titanium Alloy.', 'Location': 'MRO Bay 1, Tooling Cabinet',
              'Stock': 30, 'MRO_Instruction': 'Requires NDT inspection.'},

    # 4. Coat -> Electrical Connector
    'Coat': {'Part ID': 'ELEC-901', 'Category': 'Electrical Connector',
             'Description': '12-pin shielded connector for sensor data lines.', 'Location': 'Warehouse A, Drawer 5',
             'Stock': 250, 'MRO_Instruction': 'Refer to Schematic E901.'},

    # 5. Sandal -> Inspection Tool
    'Sandal': {'Part ID': 'MISC-T05', 'Category': 'Inspection Tool',
               'Description': 'Borescope inspection camera assembly.', 'Location': 'Calibration Lab', 'Stock': 2,
               'MRO_Instruction': 'Calibrate before use.'},

    # 6. Shirt -> Wiring Harness
    'Shirt': {'Part ID': 'ELEC-W10', 'Category': 'Wiring Harness',
              'Description': 'Engine control unit (ECU) main wiring harness.', 'Location': 'Assembly Line 4',
              'Stock': 7, 'MRO_Instruction': 'Handle with care.'},

    # 7. Sneaker -> Pneumatic Valve
    'Sneaker': {'Part ID': 'AE-V550', 'Category': 'Pneumatic Valve', 'Description': 'High-pressure air bleed valve.',
                'Location': 'MRO Bay 3, Shelf 2', 'Stock': 15, 'MRO_Instruction': 'Pressure test required.'},

    # 8. Bag -> Network Switch
    'Bag': {'Part ID': 'IT-N90', 'Category': 'Network Switch',
            'Description': 'Ruggedized Gigabit Ethernet switch for testing bay.', 'Location': 'IT Server Room',
            'Stock': 1, 'MRO_Instruction': 'Standard IT maintenance.'},

    # 9. Ankle boot -> Landing Gear Component
    'Ankle boot': {'Part ID': 'AE-L300', 'Category': 'Landing Gear Component',
                   'Description': 'Hydraulic damper piston assembly.', 'Location': 'Warehouse C, Aisle 8', 'Stock': 4,
                   'MRO_Instruction': 'Refer to Document HAL-LG-701.'}
}


# --- APPLICATION LAYER SIMULATION FUNCTION ---

def retrieve_erp_metadata(predicted_category, confidence_score):
    """
    Simulates the application receiving the AI prediction and querying the ERP.

    Args:
        predicted_category (str): The class name predicted by the AI (e.g., 'Coat').
        confidence_score (float): The certainty of the AI's prediction.
    """

    print("\n" + "#" * 70)
    print("### PHASE 3: APPLICATION (WEB/MOBILE) & ERP LINKAGE DEMO ###")
    print("#" * 70)

    # 1. AI Output Used by Application
    print(f"1. AI Model Output (Simulated Prediction):")
    print(f"   Predicted Category: {predicted_category}")
    print(f"   Confidence Score: {confidence_score:.4f} (Used for ranking results)")
    print("-" * 70)

    # 2. Query the ERP Database
    if predicted_category in ERP_METADATA_DATABASE:
        part_data = ERP_METADATA_DATABASE[predicted_category]

        # 3. Present the Final, User-Friendly Output
        print("2. Application Retrieves & Displays Full Part Metadata (REAL-TIME):")

        print("\n==================================================================")
        print(f"    PART IDENTIFIED: {part_data['Category']}")
        print(f"    PART ID (ERP KEY): {part_data['Part ID']}")
        print("==================================================================")

        print(f"    Description: {part_data.get('Description', 'N/A')}")
        print(f"    Current Stock: {part_data.get('Stock', 'N/A')}")
        print(f"    Warehouse Location: {part_data.get('Location', 'N/A')}")
        print(f"    MRO Instructions: {part_data.get('MRO_Instruction', 'N/A')}")
        print("-" * 70)

        print("✅ Successful demonstration of Visual Search to ERP Linkage!")

    else:
        print(f"3. ERROR: Part Category '{predicted_category}' not found in the ERP database.")


# --- DEMO EXECUTION (SIMULATING A USER QUERY) ---
if __name__ == "__main__":
    # We simulate a user taking a photo that the AI identifies as a 'Coat'.

    # 💡 Simulated AI Prediction Output:
    AI_PREDICTION = "Coat"
    AI_CONFIDENCE = 0.9815

    retrieve_erp_metadata(AI_PREDICTION, AI_CONFIDENCE)