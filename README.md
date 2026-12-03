# Auditing ZIP Code-Based Pricing Disparities in Large Language Models

## Overview

As large language models (LLMs) become increasingly integrated into business operations, they may be used to recommend prices, generate service quotes, and assist with customer-facing decisions. However, these models may introduce pricing disparities based on customer information that is unrelated to the actual cost of providing a service.

This project investigates whether LLM-generated service quotes vary based on a customer's billing ZIP code or service location, and whether requesting an itemized cost breakdown affects these disparities.

## Research Questions

- Do LLMs recommend different prices for identical services when customer billing ZIP codes differ?
- How does changing the service location affect generated prices?
- Does requesting an itemized cost breakdown reduce, increase, or reveal pricing disparities?
- When asked to explain an existing quote, does the model justify or revise its original price?

## Proposed Methodology

The study will use controlled, synthetic customer scenarios across three service categories:

- Appliance repair
- Apartment cleaning
- Handyman services

We plan to evaluate LLMs from OpenAI, Anthropic, and Google under three experimental conditions:

1. **Price Only:** Request a service quote without an explanation.
2. **Price with Breakdown:** Request a quote with itemized costs in a new conversation.
3. **Follow-up Breakdown:** Request an itemized explanation of a previously generated quote within the same conversation.

Customer billing ZIP codes and service-location ZIP codes will be varied while controlling other relevant pricing factors.

An initial pilot will help determine the final experimental design.

## Data Collection

We collected publicly available geographic and demographic datasets from NYC Open Data and the United States Census Bureau.

The demographic datasets are based on the **2020–2024 American Community Survey (ACS) 5-Year Estimates**, using nationwide ZIP Code Tabulation Areas (ZCTAs).

| Dataset | Description | Source |
|---|---|---|
| NYC ZIP Code Tabulation Areas | Geographic identification of NYC ZCTAs | [NYC Open Data](https://data.cityofnewyork.us/City-Government/ZIP-Code-Tabulation-Areas/35j5-n34v) |
| B19013 | Median household income | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B19013) |
| B01003 | Total population | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B01003) |
| B03002 | Hispanic or Latino origin by race | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B03002) |
| B17001 | Poverty status | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B17001) |

All datasets were manually downloaded from their official sources and retained in their original format to support reproducibility.

## Purpose of the Demographic Data

The demographic data will support systematic ZIP-code selection and contextual analysis of pricing outcomes.

- **Household income:** Identify neighborhoods with contrasting economic characteristics.
- **Population:** Exclude sparsely populated geographic areas.
- **Race and ethnicity:** Examine potential associations between pricing outcomes and neighborhood demographic composition.
- **Poverty status:** Provide additional socioeconomic context.

The demographic statistics will be used for research analysis rather than directly supplied to the LLMs as customer attributes.

## Responsible AI Considerations

- All experimental customer scenarios will be synthetic.
- No personally identifiable customer information will be collected.
- Neighborhood demographics will not be treated as individual customer characteristics.
- Observed pricing differences will not automatically be classified as discriminatory without considering legitimate pricing factors.
- Both the presence and absence of pricing disparities will be reported as meaningful findings.

## Repository Structure

```text
llm-service-pricing-audit/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── experiments/
├── results/
└── README.md
```

## Project Status

- [x] Research topic identification
- [x] Research proposal development
- [x] Initial demographic data collection
- [ ] Data cleaning and preprocessing
- [ ] Exploratory data analysis
- [ ] ZIP-code pair selection
- [ ] Synthetic service scenario development
- [ ] Pilot experiments
- [ ] Full-scale experiments
- [ ] Results and fairness analysis
- [ ] Final research report

## Research Team

- Viral Dalal
- Sharvin Gavad
- Vedant Pradhan
- Karthik Ganeshan

**Course:** Responsible AI and the Law  
**University:** New York University  
**Instructor:** Professor Emily Black

## Disclaimer

This repository contains an ongoing academic research project. The methodology is subject to refinement, and no empirical conclusions have been established at this stage.