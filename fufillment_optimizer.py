# =====================================================================
# OMNICHANNEL RETAIL FULFILLMENT OPTIMIZER
# =====================================================================
import math

# PHASE 1: INVENTORY NETWORK DATA
# Database of fulfillment nodes, inventory counts, and base handling costs
fulfillment_network = {
    "Node_A_NewYork": {"inventory_sku_001": 50, "handling_fee": 2.50, "location": (40.71, -74.00)},
    "Node_B_Ohio": {"inventory_sku_001": 200, "handling_fee": 1.10, "location": (39.96, -83.00)},
    "Node_C_Texas": {"inventory_sku_001": 0, "handling_fee": 1.50, "location": (31.96, -99.90)}
}

def calculate_distance(loc1, loc2):
    """Calculates rough Euclidean distance between two geographic coordinates."""
    return math.sqrt((loc1[0] - loc2[0])**2 + (loc1[1] - loc2[1])**2)

def optimize_routing(customer_order, customer_location):
    print(f"⚙️  [LOGISTICS ENGINE] Processing Order: {customer_order['sku']} | Qty: {customer_order['qty']}")
    
    best_node = None
    lowest_cost = float('inf')
    routing_options = []
    
    # PHASE 2: COST-MINIMIZATION ALGORITHM
    for node, data in fulfillment_network.items():
        # Check inventory availability
        if data[customer_order['sku']] >= customer_order['qty']:
            
            # Calculate dynamic shipping cost based on distance
            distance = calculate_distance(data['location'], customer_location)
            shipping_cost = distance * 0.50 # 50 cents per coordinate unit
            
            # Calculate total operational expense
            total_cost = data['handling_fee'] + shipping_cost
            routing_options.append((node, total_cost, shipping_cost))
            
            # Determine highest-efficiency routing
            if total_cost < lowest_cost:
                lowest_cost = total_cost
                best_node = node
                
    # PHASE 3: WORKFLOW OUTPUT
    print("\n=========================================================")
    print("             ROUTING OPTIMIZATION DASHBOARD              ")
    print("=========================================================")
    if not best_node:
        print("❌ ERROR: Insufficient inventory across all nodes.")
    else:
        for opt in routing_options:
            print(f"   -> {opt[0]}: Total Margin Cost = ${opt[1]:.2f}")
        print("---------------------------------------------------------")
        print(f"✅ OPTIMIZED ROUTE: Funneling order to {best_node}")
        print(f"💰 Preserved Margin. Lowest Operational Cost: ${lowest_cost:.2f}")
    print("=========================================================\n")

if __name__ == "__main__":
    # Simulate a customer order in Pennsylvania (closer to NY, but Ohio is cheaper to handle)
    test_order = {"sku": "inventory_sku_001", "qty": 1}
    customer_loc = (40.27, -76.88) 
    
    optimize_routing(test_order, customer_loc)
