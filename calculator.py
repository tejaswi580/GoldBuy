def calculate_gold_price(
    purity,
    gold_rate,
    weight,
    making_percentage,
    wastage_percentage,
    stone_charge,
    other_charge,
    gst_rate
):
    gold_value = gold_rate * weight

    making_value = gold_value * (making_percentage / 100)

    wastage_value = gold_value * (wastage_percentage / 100)

    subtotal = (
        gold_value
        + making_value
        + wastage_value
        + stone_charge
        + other_charge
    )

    gst_value = subtotal * (gst_rate / 100)

    final_price = subtotal + gst_value

    return {
        "purity": purity,
        "gold_rate": gold_rate,
        "weight": weight,
        "gold_value": gold_value,
        "making_value": making_value,
        "wastage_value": wastage_value,
        "stone_charge": stone_charge,
        "other_charge": other_charge,
        "subtotal": subtotal,
        "gst_value": gst_value,
        "final_price": final_price
    }