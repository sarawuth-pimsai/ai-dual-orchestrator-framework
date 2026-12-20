# Assumptions (all PROPOSED; approval by Founder pending)

1. PROPOSED: Month 1-3 units_sold, price_per_unit, unit_cost and fixed_costs are taken exactly as given in input/inputs.csv; no other numbers were added.
2. PROPOSED: revenue = units_sold * price_per_unit.
3. PROPOSED: variable_cost = units_sold * unit_cost (unit_cost: 12, 12, 13 from the input; it is not a column of forecast.csv).
4. PROPOSED: profit = revenue - variable_cost - fixed_costs.
5. PROPOSED: fixed_costs are 500 in each month, as given, and are charged in full every month.
6. PROPOSED: All values are whole numbers in one unspecified currency; no rounding, taxes, discounts, returns or inflation are applied.
7. PROPOSED: The TOTAL row sums units_sold, revenue, variable_cost, fixed_costs and profit. price_per_unit is left blank in TOTAL because a sum of prices has no meaning (the contract's "money columns" is read this way; owner may correct).
8. PROPOSED: Month 1-3 are consecutive months; all units sold are assumed to be paid in the same month (no receivable delay).
