# Retail Markdown Optimizer
def demand(base_demand,elasticity,discount):
    return base_demand*(1+elasticity*discount)
def profit(price,cost,base_demand,elasticity,discount,stock):
    units=min(demand(base_demand,elasticity,discount),stock)
    return units*(price*(1-discount)-cost),units
def optimise(price,cost,base_demand,elasticity,stock):
    best=None
    for pct in range(0,81,5):
        d=pct/100;p,units=profit(price,cost,base_demand,elasticity,d,stock)
        if best is None or p>best[1]:best=(d,p,units)
    return best
if __name__=="__main__":
    price,cost,base,elast,stock=2000,900,100,2.5,400
    print("Discount  Units   Profit")
    for pct in range(0,61,10):
        p,units=profit(price,cost,base,elast,pct/100,stock)
        print(f"{pct:7d}% {units:6.0f} {p:9.0f}")
    d,p,units=optimise(price,cost,base,elast,stock)
    print(f"Optimal markdown: {d:.0%} selling {units:.0f} units for Rs {p:,.0f} profit")
