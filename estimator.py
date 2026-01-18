from models import EstimateInput
import math

def calculate_estimate(input_data: EstimateInput):
    """
    Calculates roofing material estimates based on input data.
    Returns a dictionary compatible with front-end display.
    """

    # --- Shingle Calculation ---
    coverage_per_bundle_sqft = 33  # sq ft per bundle
    bundles_per_square = 3          # bundles per 100 sq ft

    # Base waste % by roof type and complexity
    base_waste_pct = 8  # default for simple gable
    if input_data.roof_type in ["hip", "mansard", "complex"]:
        base_waste_pct = 10
    if input_data.roof_plane_count >= 3 or input_data.valley_count >= 2 or input_data.dormer_count >= 3:
        base_waste_pct += 2  # extra for complexity
    if input_data.primary_pitch in ["8:12", "9:12", "10:12+"]:
        base_waste_pct += 2  # extra for steep pitch
    if input_data.override_shingle_waste_pct is not None:
        base_waste_pct = input_data.override_shingle_waste_pct

    raw_squares = input_data.total_plan_area_sqft / 100
    raw_bundles = raw_squares * bundles_per_square
    total_bundles = math.ceil(raw_bundles * (1 + base_waste_pct / 100))

    # --- Underlayment ---
    underlayment_roll_width_in = 48
    underlayment_roll_length_ft = 250
    underlayment_overlap_in = 4
    effective_width_in = underlayment_roll_width_in - underlayment_overlap_in
    coverage_per_roll_sqft = (effective_width_in / 12) * underlayment_roll_length_ft
    underlayment_waste_pct = 3
    if input_data.override_underlayment_waste_pct is not None:
        underlayment_waste_pct = input_data.override_underlayment_waste_pct
    total_underlayment = math.ceil((input_data.total_plan_area_sqft * (1 + underlayment_waste_pct / 100)) / coverage_per_roll_sqft)

    # --- Ice & Water Shield ---
    eave_depth_in = input_data.override_ice_water_eave_depth_in or 24
    ice_water_roll_width_in = 36
    ice_water_roll_length_ft = 225
    # Ice & water applied to eaves + valleys unless excluded
    ice_water_length_ft = input_data.total_eave_length_ft
    if not input_data.exclude_ice_water_valleys:
        ice_water_length_ft += input_data.total_valley_length_ft
    coverage_per_ice_water_roll_ft = ice_water_roll_length_ft  # linear coverage (width is already accounted for)
    total_ice_water_rolls = math.ceil(ice_water_length_ft / coverage_per_ice_water_roll_ft)

    # --- Drip Edge ---
    drip_edge_length_ft = input_data.total_eave_length_ft + input_data.total_rake_length_ft
    drip_edge_piece_length_ft = 10
    drip_edge_overlap_in = 4
    drip_edge_overlap_ft = drip_edge_overlap_in / 12
    total_drip_edge_pieces = math.ceil(drip_edge_length_ft / (drip_edge_piece_length_ft - drip_edge_overlap_ft))

    # --- Ridge / Hip Caps ---
    ridge_cap_bundle_coverage_ft = 20
    ridge_length_total = input_data.total_ridge_length_ft + input_data.total_hip_length_ft
    ridge_caps_bundles = math.ceil(ridge_length_total / ridge_cap_bundle_coverage_ft)

    # --- Waste Notes ---
    waste_notes = f"Shingle waste applied: {base_waste_pct}%"

    # --- Return dictionary ---
    return {
        "job_name": input_data.job_name,
        "shingles_bundles": total_bundles,
        "underlayment_rolls": total_underlayment,
        "ice_and_water_rolls": total_ice_water_rolls,
        "drip_edge_pieces": total_drip_edge_pieces,
        "ridge_caps_bundles": ridge_caps_bundles,
        "waste_percentage_shingles": base_waste_pct,
        "notes": waste_notes
    }
