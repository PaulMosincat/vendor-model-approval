# Mustafa · Week 2 independent scoring review

[Week 1 rules](../../Week-01/README.md) · [All weeks](../../README.md)

**Assignment** — Create a small fixed synthetic batch. Work out both models’ predictions and expected recommendation before consulting the shared results. This page is a worksheet. No contribution is attributed to you until you supply it.

## Define the batch

Record the batch ID, current model, requested version, reported version and bank-set maximum. Keep labels separate from input features. Use unique fictional IDs, no real customer or card data.

| Case ID | Synthetic event | Bank label | Current prediction | Update prediction |
| --- | --- | --- | --- | --- |
| Fill in | Include both fraud and legitimate examples | 1 or 0 | Flag or Clear | Flag or Clear |

## Calculate by hand

- [ ] For each model list the IDs labeled fraud but predicted Clear. These are misses.
- [ ] Separately list legitimate IDs predicted Flag. These are false alarms.
- [ ] Check evidence completeness and version match before applying the limit. Write the decision and the reason.
- [ ] Vary one input at a time. Include equality at the limit, more false alarms and a missing prediction.
- [ ] Compare with [Paul’s cases](../Paul/Test-Cases.md) and the [shared table](../README.md). Document unresolved differences and add a link to your finished batch here.
