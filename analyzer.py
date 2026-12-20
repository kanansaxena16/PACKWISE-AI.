def volume(dims):
    a,b,c=dims
    return float(a)*float(b)*float(c)

def analyze_packaging(data):
    pv=volume(data['product_dims_cm']); bv=volume(data['package_dims_cm'])
    void=max(0.0,min(100.0,(1-pv/bv)*100)) if bv else 0.0
    ratio=data['packaging_weight_g']/data['product_weight_g']*100 if data['product_weight_g'] else 0.0
    findings=[]; recs=[]; material=data['material'].lower()
    if void>=70:
        findings.append('The package bounding-box volume is much larger than the product bounding-box volume.')
        recs.append('Test a closer-fitting package while retaining validated cushioning and handling protection.')
    elif void>=40:
        findings.append('There may be an opportunity to reduce unused internal space.')
        recs.append('Compare smaller package sizes and run transit-protection tests.')
    else: findings.append('The geometric void-space estimate is relatively limited.')
    if ratio>30:
        findings.append('Packaging weight is high relative to product weight.')
        recs.append('Review secondary packaging and fillers; do not remove protective elements without testing.')
    elif ratio>10:
        findings.append('Packaging contributes a noticeable share of shipment weight.')
        recs.append('Compare lighter materials with equivalent protection and end-of-life performance.')
    if 'mixed' in material:
        findings.append('Mixed-material packaging may be harder to separate for recycling.')
        recs.append('Where technically suitable, investigate mono-material or clearly separable components.')
    if data['category'].startswith('Food'):
        recs.append('Validate food-contact compliance, moisture barrier and shelf-life requirements.')
    if data['category'].startswith('Healthcare'):
        recs.append('Retain required tamper evidence, barrier performance, traceability and regulatory specifications.')
    if data['protection']=='High / fragile':
        recs.append('Validate drop, vibration and compression performance before changing cushioning.')
    score=round(max(0,min(100,100-void*.45-min(ratio,100)*.35-(12 if 'mixed' in material else 0))))
    alt=[round(x*1.08,1) for x in data['product_dims_cm']]
    alternative=f"Prototype a package around {alt[0]} × {alt[1]} × {alt[2]} cm, then add only the clearance and protection required by product testing. This is a sizing hypothesis, not a production specification."
    return {'product_volume_cm3':pv,'package_volume_cm3':bv,'void_space_pct':void,'packaging_to_product_ratio':ratio,'efficiency_score':score,'findings':findings,'recommendations':recs,'alternative':alternative}
