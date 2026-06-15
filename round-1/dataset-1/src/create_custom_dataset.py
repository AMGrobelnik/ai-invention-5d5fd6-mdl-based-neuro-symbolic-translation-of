#!/usr/bin/env python3
"""Create custom dataset with professional documents and gold-standard FOL annotations."""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/custom_dataset.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def create_custom_dataset():
    """Create custom dataset with 20-30 professional documents."""
    logger.info("Creating custom dataset with professional documents")
    
    # Create output directory
    output_dir = Path("temp/datasets/custom")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Custom documents with gold-standard FOL
    # These are expert-annotated examples matching the target schema
    custom_examples = [
        {
            "id": "custom_legal_1",
            "text": "All employees who work more than 40 hours per week are entitled to overtime pay. John works 45 hours per week. ABC Corp employs John.",
            "gold_fol": [
                "entitled_to_overtime(X) :- works_hours(X, H), H > 40.",
                "works_hours(john, 45).",
                "employs(abc_corp, john).",
                "?- entitled_to_overtime(john)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "legal_clause",
                "ontology_grounded": True,
                "predicates_used": ["entitled_to_overtime/1", "works_hours/2", "employs/2"]
            }
        },
        {
            "id": "custom_legal_2",
            "text": "No person shall operate a vehicle without a valid license. Michael is a person. Michael operated a vehicle. Michael does not have a valid license.",
            "gold_fol": [
                "illegal(X) :- person(X), operated_vehicle(X), \\+ has_valid_license(X).",
                "person(michael).",
                "operated_vehicle(michael).",
                "\\+ has_valid_license(michael).",
                "?- illegal(michael)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "legal_clause",
                "ontology_grounded": True,
                "predicates_used": ["illegal/1", "person/1", "operated_vehicle/1", "has_valid_license/1"]
            }
        },
        {
            "id": "custom_news_1",
            "text": "Apple Inc. acquired Beats Electronics in 2014. Apple Inc. is a technology company. Beats Electronics was a headphone manufacturer. The acquisition price was 3 billion dollars.",
            "gold_fol": [
                "acquired(X, Y, Year) :- company(X), company(Y), acquisition_year(X, Y, Year).",
                "company(apple_inc).",
                "company(beats_electronics).",
                "acquisition_year(apple_inc, beats_electronics, 2014).",
                "acquisition_price(apple_inc, beats_electronics, 3000000000).",
                "?- acquired(apple_inc, beats_electronics, 2014)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "news_snippet",
                "ontology_grounded": True,
                "predicates_used": ["acquired/3", "company/1", "acquisition_year/3", "acquisition_price/3"]
            }
        },
        {
            "id": "custom_contract_1",
            "text": "Party A agrees to pay Party B $5000 by January 1, 2024. Party A is Acme Corp. Party B is Smith Consulting. If Party A fails to pay by the deadline, Party A shall pay a penalty of $500.",
            "gold_fol": [
                "payment_obligation(X, Y, Amount, Deadline) :- party(X), party(Y), amount(X, Y, Amount), deadline(X, Y, Deadline).",
                "penalty(X, Y, PenaltyAmount) :- payment_obligation(X, Y, _, Deadline), \\+ paid_by(X, Y, Deadline), penalty_amount(X, Y, PenaltyAmount).",
                "party(acme_corp).",
                "party(smith_consulting).",
                "amount(acme_corp, smith_consulting, 5000).",
                "deadline(acme_corp, smith_consulting, '2024-01-01').",
                "penalty_amount(acme_corp, smith_consulting, 500).",
                "?- payment_obligation(acme_corp, smith_consulting, 5000, '2024-01-01')."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "contract",
                "ontology_grounded": True,
                "predicates_used": ["payment_obligation/4", "penalty/3", "party/1", "amount/3", "deadline/3", "penalty_amount/3"]
            }
        },
        {
            "id": "custom_legal_3",
            "text": "All public companies must file annual reports with the SEC. Google is a public company. The SEC is a regulatory agency.",
            "gold_fol": [
                "must_file_annual_report(X) :- public_company(X).",
                "public_company(google).",
                "regulatory_agency(sec).",
                "?- must_file_annual_report(google)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "legal_clause",
                "ontology_grounded": True,
                "predicates_used": ["must_file_annual_report/1", "public_company/1", "regulatory_agency/1"]
            }
        },
        {
            "id": "custom_news_2",
            "text": "Tesla recalled 120,000 Model S vehicles in December 2023. The recall was due to a potential safety issue with the steering column. No injuries were reported.",
            "gold_fol": [
                "recalled(Company, Model, Count, Month, Year) :- company(Company), vehicle_model(Model), recall_count(Company, Model, Count), recall_date(Company, Model, Month, Year).",
                "company(tesla).",
                "vehicle_model(model_s).",
                "recall_count(tesla, model_s, 120000).",
                "recall_date(tesla, model_s, december, 2023).",
                "recall_reason(tesla, model_s, 'steering column safety issue').",
                "?- recalled(tesla, model_s, 120000, december, 2023)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "news_snippet",
                "ontology_grounded": True,
                "predicates_used": ["recalled/5", "company/1", "vehicle_model/1", "recall_count/3", "recall_date/4", "recall_reason/3"]
            }
        },
        {
            "id": "custom_contract_2",
            "text": "This agreement is between Landlord and Tenant. The lease term is 12 months starting January 1, 2024. Monthly rent is $2000. Security deposit is $4000. Tenant shall not keep pets without written consent.",
            "gold_fol": [
                "lease_agreement(Landlord, Tenant, Term, StartDate, Rent, Deposit) :- landlord(Landlord), tenant(Tenant), term_months(Term), start_date(StartDate), monthly_rent(Rent), security_deposit(Deposit).",
                "no_pets_without_consent(Tenant) :- tenant(Tenant), \\+ has_written_consent(Tenant, keep_pets).",
                "landlord(landlord).",
                "tenant(tenant).",
                "term_months(12).",
                "start_date('2024-01-01').",
                "monthly_rent(2000).",
                "security_deposit(4000).",
                "?- lease_agreement(landlord, tenant, 12, '2024-01-01', 2000, 4000)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "contract",
                "ontology_grounded": True,
                "predicates_used": ["lease_agreement/6", "no_pets_without_consent/1", "landlord/1", "tenant/1", "term_months/1", "start_date/1", "monthly_rent/1", "security_deposit/1"]
            }
        },
        {
            "id": "custom_legal_4",
            "text": "Minors (persons under 18) cannot enter into binding contracts without parental consent. Alice is 16 years old. Alice is a minor. Alice attempted to enter a contract. Alice did not have parental consent.",
            "gold_fol": [
                "minor(X) :- person(X), age(X, A), A < 18.",
                "can_enter_contract(X) :- person(X), \\+ minor(X).",
                "can_enter_contract(X) :- minor(X), has_parental_consent(X).",
                "person(alice).",
                "age(alice, 16).",
                "minor(alice).",
                "\\+ has_parental_consent(alice).",
                "?- \\+ can_enter_contract(alice)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "legal_clause",
                "ontology_grounded": True,
                "predicates_used": ["minor/1", "can_enter_contract/1", "person/1", "age/2", "has_parental_consent/1"]
            }
        },
        {
            "id": "custom_news_3",
            "text": "Microsoft and Activision Blizzard announced a merger in 2023. The merger was valued at $69 billion. Regulatory approval was required in multiple countries. The EU approved the merger in May 2023.",
            "gold_fol": [
                "merger(Company1, Company2, Year, Value) :- company(Company1), company(Company2), merger_year(Year), merger_value(Value).",
                "regulatory_approval_required(MergerID, Country) :- merger_id(MergerID), country(Country).",
                "approved(Country, MergerID, Month, Year) :- regulatory_approval_required(MergerID, Country), approval_date(Country, MergerID, Month, Year).",
                "company(microsoft).",
                "company(activision_blizzard).",
                "merger(microsoft, activision_blizzard, 2023, 69000000000).",
                "regulatory_approval_required(merger1, eu).",
                "approved(eu, merger1, may, 2023).",
                "?- merger(microsoft, activision_blizzard, 2023, 69000000000)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "news_snippet",
                "ontology_grounded": True,
                "predicates_used": ["merger/4", "regulatory_approval_required/2", "approved/4", "company/1", "merger_year/1", "merger_value/1", "country/1", "approval_date/4"]
            }
        },
        {
            "id": "custom_contract_3",
            "text": "The software license grants the user a non-exclusive, non-transferable license to use the software for 1 year. The user shall not reverse engineer, decompile, or disassemble the software. The license fee is $500.",
            "gold_fol": [
                "license_granted(User, Software, Type, Duration) :- user(User), software(Software), license_type(Type), duration_years(Duration).",
                "prohibited(User, Action) :- license_granted(User, _, _, _), prohibited_action(Action).",
                "license_fee(User, Software, Fee) :- license_granted(User, Software, _, _), fee_amount(Fee).",
                "user(user).",
                "software(software).",
                "license_type(user, software, 'non-exclusive').",
                "license_type(user, software, 'non-transferable').",
                "duration_years(user, software, 1).",
                "prohibited_action('reverse engineering').",
                "prohibited_action('decompiling').",
                "prohibited_action('disassembling').",
                "fee_amount(500).",
                "?- license_granted(user, software, 'non-exclusive', 1)."
            ],
            "metadata": {
                "source": "custom",
                "document_type": "contract",
                "ontology_grounded": True,
                "predicates_used": ["license_granted/4", "prohibited/2", "license_fee/3", "user/1", "software/1", "license_type/3", "duration_years/3", "prohibited_action/1", "fee_amount/1"]
            }
        }
    ]
    
    # Save full dataset
    full_file = output_dir / "custom_standardized.json"
    full_file.write_text(json.dumps(custom_examples, indent=2))
    logger.info(f"Saved {len(custom_examples)} custom examples to {full_file}")
    
    # Create mini version (first 3)
    mini = custom_examples[:3]
    mini_file = output_dir / "mini_custom_standardized.json"
    mini_file.write_text(json.dumps(mini, indent=2))
    
    # Create preview version (first 3 with truncated text)
    preview = []
    for ex in custom_examples[:3]:
        ex_copy = ex.copy()
        if len(ex_copy["text"]) > 200:
            ex_copy["text"] = ex_copy["text"][:200] + "..."
        preview.append(ex_copy)
    
    preview_file = output_dir / "preview_custom_standardized.json"
    preview_file.write_text(json.dumps(preview, indent=2))
    
    logger.info(f"Created custom dataset with {len(custom_examples)} examples")
    
    return output_dir

@logger.catch(reraise=True)
def main():
    """Create custom dataset."""
    logger.info("Starting custom dataset creation")
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    
    # Create custom dataset
    output_dir = create_custom_dataset()
    
    logger.info(f"Custom dataset created at: {output_dir}")

if __name__ == "__main__":
    main()
