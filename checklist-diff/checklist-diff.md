# checklist.csv: main vs checklist/eval-version

main: 101 rows → branch: 89 rows. Rows paired by meaning (all item names changed). Definitions: ~~removed~~ **added**.

## Summary

| # | item (original term, semicolon indicates combination of items) | [Evaluator item terms](https://github.com/FAIR4AI-Bio/evaluator/blob/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/CHECKLIST.csv) |
|---|---|---|
| 1 | title (or pretty name (IO)) | Descriptive Dataset Title |
| 2 | summary/abstract; Summary; Content (IO) | Comprehensive Dataset Abstract |
| 3 | Purpose (IO) | Dataset Purpose and Scope |
| 4 | DOI (of dataset) | Dataset Persistent Identifier (DOI) |
| 5 | Keywords/Tags (IO) | Descriptive Keywords and Tags |
| 6 | Homepage (IO) | Project Homepage URL |
| 7 | Repository (IO) | Code Repository Link |
| 8 | Paper (IO) | Canonical Descriptor Publication |
| 9 | publisher | Data Publisher and Host |
| 10 | Data Citation | Formatted Data Citation |
| 11 | creators; Author | Dataset Creators and Authors |
| 12 | Author ORCID | Author Persistent Identifiers |
| 13 | Curated by | Data Curator Attribution |
| 14 | Dataset Card Author(s) | Dataset Card Authorship |
| 15 | Dataset Card Contact | Dataset Card Contact Point |
| 16 | Expert Contact | Domain Expert Contact Point |
| 17 | Funder description | Funder Information |
| 18 | Funding ID (e.g., grant number) | Grant and Award Identifier |
| 19 | Non-author contributors | Contributor Acknowledgements |
| 20 | License | Dataset License Specification |
| 21 | Standardized/Machine-readable? | Standardized Machine-Readable License |
| 22 | Permission to take observations | Collection Permits and Legal Governance |
| 23 | Agent granting permission to take observations | Authorizing Agency Attribution |
| 24 | People stewarding observations | Indigenous and Community Stewardship |
| 25 | Personal and Sensitive Information; Data Anonymization | Sensitive Data Handling and Obfuscation |
| 26 | Restricted Data Access | Access Restriction Justification |
| 27 | Secure Access | Secure Access Procedure |
| 28 | Direct Download | Direct Download Access |
| 29 | Cloud Access | Cloud-Native Storage Access |
| 30 | API Available | Programmatic API Availability |
| 31 | API Type | API Architecture Specification |
| 32 | API reference/documentation | API Reference Documentation |
| 33 | rate limit | API Rate Limiting Policy |
| 34 | Open Format | Open and Non-Proprietary Formats |
| 35 | Multiple Formats | Multi-Format Distribution |
| 36 | Machine-readable Format | Machine-Readable Serialization |
| 37 | Is it experimental data | Study Design Typology |
| 38 | if yes, design description | Experimental Factor Specification |
| 39 | Data Source Type | Data Modality and Origin Type |
| 40 | date created observed in the field; collection date or date range | Observation Temporal Extent |
| 41 | **NEW** | Observation Timestamp Precision |
| 42 | Action and timestamp taken towards observation | Operational Event Logging and Context |
| 43 | Sensor Metadata (link) | Sensor and Instrument Metadata |
| 44 | resolution information (quant...) | Quantitative Resolution Metrics |
| 45 | (blank row 42) | Specimen and Sample Preparation |
| 46 | **NEW** | Physical Voucher Deposition and Identifiers |
| 47 | Part of larger collection? | Parent Observatory and Program Membership |
| 48 | file format; file format | Standardized File Formats |
| 49 | dataset structure/format; dataset structure/format | Dataset Directory Structure |
| 50 | data instances (file descriptions, e.g., shards); data instances (file descriptions, e.g., shards) | File Instance Inventory |
| 51 | Data organization | Relational Data Architecture |
| 52 | Data Dictionary / Codebook | Data Dictionary and Codebook |
| 53 | Features | Feature Attribute Specification |
| 54 | Unit Consistency | Standardized Measurement Units |
| 55 | Language (for text data - IO) | Natural Language Specification |
| 56 | Technical specs | Technical and Storage Specifications |
| 57 | Is machine ready? (IO/ESIP) | Machine Ingestion Readiness |
| 58 | Curation Rationale | Curation and Filtering Rationale |
| 59 | Outlier removal | Outlier Detection and Filtering |
| 60 | Data Gridding | Spatial Gridding and Interpolation |
| 61 | Have null values/gaps been filled? (ESIP) | Missing Data Imputation Status |
| 62 | Is the gapfilling method described? | Gap-Filling Methodology |
| 63 | Labeling/re-labeling | Annotation and Labeling Protocol |
| 64 | Splits | Machine Learning Data Splits |
| 65 | is it finished? does it have all expected information? | Dataset Completeness Verification |
| 66 | have all required quality checks been completed?; real-time vs quality-controlled (raw vs processed); quality procedures | Quality Assurance Maturity Level |
| 67 | controlled vocabulary | Controlled Vocabulary Alignment |
| 68 | peer review | Peer Review and Expert Curation |
| 69 | timeliness of data? | Update Frequency and Cadence |
| 70 | checksums (of full, images, etc.) | Dataset Integrity Checksums |
| 71 | Source Data Producers | Source Data Producer Attribution |
| 72 | citation of subsumed datasets; Source data DOI; Source Data / Data Source; Data Source | Upstream Source Attribution and DOIs |
| 73 | Source data checksums | Source Data Cryptographic Checksums |
| 74 | Provenance Tracking | Data Provenance Traceability |
| 75 | (blank row 97) | Processing Environment and Software |
| 76 | Is traceable | Source Lineage Traceability |
| 77 | Storage Conditions | Data Custody and Storage Provenance |
| 78 | Is task ready (list of tasks) | Documented Task Readiness |
| 79 | Supported Tasks and Leaderboards | Baseline Model Benchmarks |
| 80 | Usage Guidelines - Recommendations | Recommended Use Guidelines |
| 81 | Example Code (can be pointer to repo) | Example Code |
| 82 | Bias | Known Dataset Biases |
| 83 | Risks | Model Reuse Risks |
| 84 | Limitations | Dataset Limitations |
| 85 | AI/ML Usage History | AI Model Heritage and Precedent |
| 86 | Usage Recommendations: Out-of-Scope | Out-of-Scope Applications |
| 87 | Related dataset (IO) | Companion and Peer Dataset Linkages |
| 88 | Related paper (cited by?) (IO) | Downstream Literature Citations |
| 89 | Reporting Issues | Issue Reporting Channel |

## Old rows dropped (no counterpart on branch)

- **data processing steps done** (Completeness): Whether and which data-processing steps were applied to reach the current form. Ref: EML dataset/methods/methodStep; schema.org sc:measurementTechnique. Indicate whether data units or categorical values have been transformed from their original raw form.

## Details

### 1. Descriptive Dataset Title
**Old: title (or pretty name (IO))**  (main line 22)

> ~~The human-readable name of the dataset,~~ **Dataset has a clear, human-readable, descriptive title** distinct from ~~a~~ repository ~~slug (account/repo-name). Ex: "KABR Raw Videos" instead of "Imageomics/KABR-raw-videos". Ref: schema.org sc:name; EML dataset/title; DataCite titles/title.~~ **slugs or file path names.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory for all datasets). |
| FAIR_category |  | Findable |
| note | proposed definition generated by Claude  Ex: 2018 NEON Ethanol-preserved Ground Beetles, different from repo name (2018-NEON-beetles) | proposed definition generated by Claude  Ex: 2018 NEON Ethanol-preserved Ground Beetles, different from repo name (2018-NEON-beetles)  Sourced from the Imageomics dataset card checklist. |
| required | core |  |

### 2. Comprehensive Dataset Abstract
**Old: summary/abstract** (primary)  (main line 23)

> ~~Croissant: description~~ **Dataset metadata includes a scientific description, summary, or abstract describing background, methods, scope, and findings.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory for all datasets). |
| FAIR_category |  | Findable |
| note |  | Use-case: Needed, but maybe not for initial browsing? |
| required | core |  |

**Old: Summary** (merged in)  (main line 11)

> OLD: A short, human-readable summary of the dataset, briefer than the full abstract, suitable for catalog display. Ref: schema.org sc:abstract (short) vs sc:description (full); EML dataset/abstract.

**Old: Content (IO)** (merged in)  (main line 6)

> OLD: short summary of content: what, where, when, how

### 3. Dataset Purpose and Scope
**Old: Purpose (IO)**  (main line 5)

> ~~short intended use at compilation/collection: why experimental/general monitoring - like a quick reference for what biases may exist in these data~~ **Dataset documentation explicitly defines the primary scientific objectives, ecological research questions, target biological/environmental phenomena, and collection rationale.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory baseline for all datasets). |
| FAIR_category |  | Findable \| Reusable |
| subCategory | Data description | Data Description |
| note | General, this data is for ... e.g., specifically for identifying animal behaviors in Kenyan ungulates from drone footage vs. for estimating population size of Grevy's zebras across Kenya | General, this data is for ... e.g., specifically for identifying animal behaviors in Kenyan ungulates from drone footage vs. for estimating population size of Grevy's zebras across Kenya  Sourced from the Imageomics dataset card checklist. |
| required | core |  |

### 4. Dataset Persistent Identifier (DOI)
**Old: DOI (of dataset)**  (main line 95)

> ~~The persistent digital object identifier (DOI) for this dataset. Ref: schema.org sc:identifier; DataCite identifier; EML alternateIdentifier.~~ **Dataset is assigned a globally unique, persistent, and resolvable Digital Object Identifier (DOI).**

| column | main | branch |
|---|---|---|
| useCaseCondition |  | Dataset is a private pre-publication draft not yet assigned a DOI. |
| FAIR_category |  | Findable |
| AI_FAIR_metadataCriteria | Provenance/Structural | Structural \| Provenance |
| mappedEML | dataset/methods/methodStep/dataSource/distribution/online/url | dataset/alternateIdentifier |
| note | DOI for this dataset. GM: Shouldn't the DOI for this dataset be listed under General Information, or similar (or not as part of Provenance metadata anyways)? | DOI for this dataset. GM: Shouldn't the DOI for this dataset be listed under General Information, or similar (or not as part of Provenance metadata anyways)? [Claude Code inferred: Use-case scope (Condition) = All use cases (was blank)] |
| required | core |  |

### 5. Descriptive Keywords and Tags
**Old: Keywords/Tags (IO)**  (main line 12)

> ~~Croissant:~~ **Dataset metadata includes thematic** keywords **and taxonomy tags to facilitate discoverability in search catalogs.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (applies to all datasets). |
| FAIR_category |  | Findable |
| AI_FAIR_metadataCriteria |  | Structural \| Scientific |
| note |  | Sourced from the Imageomics dataset card checklist. |
| required | core |  |

### 6. Project Homepage URL
**Old: Homepage (IO)**  (main line 14)

> **Dataset metadata includes a resolvable** URL **pointing** to ~~description of dataset (may not exist~~ **the official project** or ~~point to~~ resource ~~homepage)~~ **landing page.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is an independent, standalone release without an associated project website. |
| FAIR_category |  | Findable |
| AI_FAIR_metadataCriteria | Provenance/Scientific | Scientific \| Provenance |
| note | Ex: for TreeOfLife-200M, has homepage | Ex: for TreeOfLife-200M, has homepage  Sourced from the Imageomics dataset card checklist. |
| required | core |  |

### 7. Code Repository Link
**Old: Repository (IO)**  (main line 15)

> ~~URL of~~ **Dataset metadata links to the version-controlled code** repository used for dataset ~~curation/processing~~ **curation, preprocessing, or pipeline ingestion.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - programmatic/ML use | No specialized code or scripts were developed to curate or process the dataset. |
| FAIR_category |  | Findable \| Reusable |
| AI_FAIR_metadataCriteria | structural | Structural \| Provenance |
| mappedEML | dataset/publisher | dataset/methods/methodStep/software |
| mappedSOSO | sc:url | sc:codeRepository |
| note | Ex: for TreeOfLife-200M, has repository (TreeOfLife-toolbox) | Ex: for TreeOfLife-200M, has repository (TreeOfLife-toolbox)  Sourced from the Imageomics dataset card checklist. |
| required | core |  |

### 8. Canonical Descriptor Publication
**Old: Paper (IO)**  (main line 17)

> ~~Canonical~~ **Dataset metadata references the canonical peer-reviewed** publication **or data paper** describing the ~~data (e.g., dataset descriptor). there should only be one~~ **dataset.**

| column | main | branch |
|---|---|---|
| useCaseCondition | If published | Dataset has not been described in a published scientific paper or preprint. |
| FAIR_category |  | Findable \| Reusable |
| AI_FAIR_metadataCriteria | Provenance/Scientific | Scientific \| Provenance |
| note | Ex: Paper for TreeOfLife-200M: BioCLIP 2: Emergent Properties from Scaling Hierarchical Contrastive Learning | Ex: Paper for TreeOfLife-200M: BioCLIP 2: Emergent Properties from Scaling Hierarchical Contrastive Learning  Sourced from the Imageomics dataset card checklist. |
| required | core |  |

### 9. Data Publisher and Host
**Old: publisher**  (main line 25)

> ~~Site on which~~ **Dataset metadata explicitly identifies** the ~~dataset is published (e.g., Hugging Face~~ **publishing organization, data center,** or ~~Zenodo). From the first pass perspective, this provides context for what more detailed questions and how they can be asked.~~ **hosting repository platform.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory for all datasets). |
| FAIR_category |  | Findable \| Accessible |
| AI_FAIR_metadataCriteria | Provenance/Structural (e.g., HF explains access) | Structural \| Provenance |
| note | Publisher = e.g., HF or Zenodo? SR: this term was flagged as ambiguous in the feedback document especially for existing resources EC: schema.org definition is ambiguous to me too--good question to the group | Publisher = e.g., HF or Zenodo? SR: this term was flagged as ambiguous in the feedback document especially for existing resources EC: schema.org definition is ambiguous to me too--good question to the group  Use-case: General where is it, need to know for API/what deeper questions can be asked (from the first pass perspective) |
| required | core |  |

### 10. Formatted Data Citation
**Old: Data Citation**  (main line 89)

> ~~citation for this dataset (bibtex,~~ **Dataset provides recommended, pre-formatted bibliographic citations in standard scientific styles (e.g.,** APA, ~~etc.)~~ **BibTeX).**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory for scientific attribution). |
| FAIR_category |  | Findable \| Reusable |
| subCategory | citation for "this dataset" | Citation |
| mappedEML | dataset/methods/methodStep/dataSource/alternateIdentifier | dataset/alternateIdentifier |
| required | recommended |  |

### 11. Dataset Creators and Authors
**Old: creators** (primary)  (main line 21)

> ~~Who made this product (derived datasets have questions later)~~ **Dataset metadata explicitly identifies all primary authors, scientific investigators, and creator organizations responsible for data generation and curation.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory baseline attribution for all datasets). |
| FAIR_category |  | Reusable |
| broadCategories | General Information | Provenance |
| subCategory | Standard Metadata | Citation |
| croissantScope | croissant-partial | croissant-native |
| note | SR: this term was flagged as ambiguous in the feedback document Ex: TreeOfLife-200M, Curated by: Jianyang Gu, Samuel Stevens, Elizabeth G. Campolongo, Matthew J. Thompson, Net Zhang, Jiaman Wu, Andrei Kopanev, and Alexander E. White | For the croissant mapping in this section of the checklist we will need to be mapping to PROV ontology as described: https://docs.mlcommons.org/croissant/docs/croissant-spec-1.1.html#provenance-representation] |
| required | core |  |

**Old: Author** (merged in)  (main line 83)

> OLD: The entity (person, organization, device??, or system) responsible for creating or revising a piece of biological data.

### 12. Author Persistent Identifiers
**Old: Author ORCID**  (main line 84)

> ~~The Open Researcher~~ **Dataset metadata provides persistent digital person identifiers (e.g., ORCID iDs) for all human authors** and ~~Contributor Identificaton (ORCID) for the author. The ORCID is a unique, persistent identifier that is free of charge~~ **contributors** to ~~researchers. https://info.orcid.org/what-is-orcid/~~ **resolve identity ambiguities.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset creator is exclusively an institutional body, automated sensor network, or government agency with no human authors. |
| FAIR_category |  | Findable \| Reusable |
| subCategory | citation for "this dataset" | Citation |
| mappedEML | dataset/methods/methodStep/dataSource/creator/userId[@directory="orcid"] | dataset/creator/userId[@directory="orcid"] |
| required | recommended |  |

### 13. Data Curator Attribution
**Old: Curated by**  (main line 85)

> ~~The entity (person, organization, device,~~ **Dataset metadata distinguishes and attributes data curators who organized, cleaned,** or ~~system) who curates, researces, and manages~~ **formatted** the ~~dataset.~~ **dataset, e.g., for AI readiness.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset creator(s)/author(s) performed all curation directly with no separate curation personnel. |
| FAIR_category |  | Reusable |
| subCategory | citation for "this dataset" | Citation |
| mappedEML | dataset/methods/methodStep/dataSource/associatedParty | dataset/associatedParty |
| required | recommended |  |

### 14. Dataset Card Authorship
**Old: Dataset Card Author(s)**  (main line 86)

> ~~The author (person, organization) of~~ **Dataset metadata attributes** the ~~dataset's card. The person that has compiled~~ **specific authors responsible for writing and maintaining** the ~~structured, human-readable summary of the dataset.~~ **dataset card / documentation.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | No standalone dataset card or documentation sheet exists for the dataset. |
| FAIR_category |  | Reusable |
| subCategory | citation for "this dataset" | Citation |
| mappedEML | dataset/methods/methodStep/dataSource/associatedParty | dataset/associatedParty |
| required | recommended |  |

### 15. Dataset Card Contact Point
**Old: Dataset Card Contact**  (main line 87)

> ~~Contact information~~ **Dataset documentation provides a monitored contact email or communication channel** for ~~the dataset card author(s).~~ **documentation queries.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | No dataset card exists. |
| FAIR_category |  | Reusable |
| subCategory | citation for "this dataset" | Citation |
| mappedEML | dataset/methods/methodStep/dataSource/contact | dataset/contact |
| required | recommended |  |

### 16. Domain Expert Contact Point
**Old: Expert Contact**  (main line 88)

> ~~Contact~~ **Dataset metadata provides direct, monitored contact details** for ~~a~~ domain ~~expert on~~ **specialists qualified to resolve scientific, taxonomic, or ecological ambiguities during data reuse. Primary author or creator contact information may qualify if they represent** the ~~data, who may differ from~~ **domain experts for** the ~~dataset-card author. Ref: schema.org sc:contactPoint; DataCite contributor[ContactPerson]; EML methods/methodStep/dataSource/contact.~~ **dataset.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - esp. specialized domains | Never NA (essential operational requirement for resolving domain ambiguities in ML training). |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance | Provenance \| Governance |
| subCategory | citation for "this dataset" | Citation |
| mappedEML | dataset/methods/methodStep/dataSource/contact | dataset/contact |
| required | core |  |

### 17. Funder Information
**Old: Funder description**  (main line 2)

> ~~Entity that funded the creation of this data. Croissant: funder~~ **Dataset metadata explicitly identifies all funding entities and sponsoring organizations responsible for data creation.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Funder | Dataset was generated without external funding or sponsor support. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance, could be scientific | Scientific \| Provenance |
| required | core |  |

### 18. Grant and Award Identifier
**Old: Funding ID (e.g., grant number)**  (main line 3)

> ~~grant/award number (https://schema.org/Grant?)~~ **Dataset metadata specifies formal grant, award, or contract numbers associated with funding sources.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Funding ID | Dataset was produced without formal grants or award identifiers. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance, could be scientific | Scientific \| Provenance |
| mappedSOSO | sc:funder | sc:funder/sc:identifier |
| required | core |  |

### 19. Contributor Acknowledgements
**Old: Non-author contributors**  (main line 4)

> ~~Acknowledgement/List of~~ **Dataset metadata acknowledges non-author** contributors ~~not included~~ **and specifies their roles** in ~~the author list. Croissant: contributor~~ **data collection, processing, or curation.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Outside contributors | Dataset creation was executed solely by the primary authors with no external contributors. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance, could be scientific | Scientific \| Provenance |
| required | recommended |  |

### 20. Dataset License Specification
**Old: License**  (main line 78)

> ~~sc:license works~~ **Dataset metadata explicitly defines legal terms of use, redistribution rights, and licensing terms.**

| column | main | branch |
|---|---|---|
| useCaseCondition |  | Never NA (mandatory for open data and AI pipelines). |
| FAIR_category |  | Accessible \| Reusable |
| AI_FAIR_metadataCriteria | Provenance | Provenance \| Governance |
| subCategory | License/ Usage Rights | License & Rights |
| note |  | [Claude Code inferred: Use-case scope (Condition) = All use cases (was blank)] |
| required | core |  |

### 21. Standardized Machine-Readable License
**Old: Standardized/Machine-readable?**  (main line 79)

> ~~Indicate whether or not the~~ **Dataset** license ~~can be read by a computer without any human intervention.~~ **is expressed via standardized, machine-readable identifier schemes (e.g., SPDX identifier, Creative Commons URI).**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (applies to all licensed datasets). |
| FAIR_category |  | Accessible \| Reusable |
| AI_FAIR_metadataCriteria | Provenance/Structural | Structural \| Provenance |
| subCategory | License/ Usage Rights | License & Rights |
| croissantScope | croissant-partial | croissant-native |
| required | recommended |  |

### 22. Collection Permits and Legal Governance
**Old: Permission to take observations**  (main line 99)

> ~~over time.~~ **Dataset metadata documents formal scientific collection permits, landowner permissions, and ethical research authorizations.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Governed/CARE; Indigenous/community data | Observations were collected in public open spaces or digital platforms where no collection permits are required. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance | Provenance \| Governance |
| subCategory |  | Governance |
| mappedEML |  | dataset/methods/methodStep |
| mappedDataCite |  | descriptions/description[@descriptionType="Other"] |
| mappedSOSO |  | sc:conditionsOfAccess |
| mappedCroissant |  | sc:conditionsOfAccess |
| required | core |  |

### 23. Authorizing Agency Attribution
**Old: Agent granting permission to take observations**  (main line 100)

> ~~Who~~ **Dataset metadata explicitly identifies the governing agencies, Indigenous authorities, or institutions that** granted ~~the permission to collect the tangible object, material, or resource, or the intangible knowledges or information.~~ **collection permits.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Governed/CARE; Indigenous/community data | No collection permits or access authorizations were required. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance | Provenance \| Governance |
| subCategory |  | Governance |
| mappedEML |  | dataset/associatedParty |
| mappedDataCite |  | contributors/contributor[@contributorType="Other"] |
| mappedSOSO |  | sc:provider |
| mappedCroissant |  | sc:provider |
| required | core |  |

### 24. Indigenous and Community Stewardship
**Old: People stewarding observations**  (main line 101)

> ~~The~~ **Dataset documentation identifies the** Indigenous Peoples to whom the tangible object, material, or resource, or the intangible **knowledges or information was generated, produced, or collected. Ref: IEEE CARE**

| column | main | branch |
|---|---|---|
| useCaseCondition | Governed/CARE; Indigenous/community data | Dataset collected in jurisdictions or contexts where Indigenous/community data sovereignty is not applicable. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance | Provenance \| Governance |
| subCategory |  | Governance |
| required | core |  |

### 25. Sensitive Data Handling and Obfuscation
**Old: Personal and Sensitive Information** (primary)  (main line 80)

> ~~Presence~~ **Dataset documentation demonstrates compliance with privacy, human subject,** and ~~handling of personal~~ **endangered species protections, detailing any obfuscation, spatial fuzzing,** or ~~sensitive content (human subjects, endangered-species locations). Ref: no native schema.org/Croissant term (governance extension candidate); cf. CARE Principles.~~ **redaction protocols applied to the payload.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Human/sensitive data; endangered species | Dataset contains strictly non-sensitive, widely distributed taxa or purely abiotic observations with zero PII or sensitive localities. |
| FAIR_category |  | Accessible \| Reusable |
| AI_FAIR_metadataCriteria | Provenance/Scientific | Scientific \| Provenance \| Governance |
| subCategory | Security / Privacy | Security & Privacy |
| mappedEML |  | dataset/methods/qualityControl |
| mappedDataCite |  | descriptions/description[@descriptionType="Other"] |
| mappedSOSO |  | sc:conditionsOfAccess |
| mappedCroissant |  | sc:conditionsOfAccess |
| required | core |  |

**Old: Data Anonymization** (merged in)  (main line 45)

> OLD: For social science or human biological datasets, have the data been anonymized to remove any personally identifiable indicators?

### 26. Access Restriction Justification
**Old: Restricted Data Access**  (main line 81)

> ~~Conditions~~ **Dataset metadata explicitly documents the conservation justifications, legal mandates, or policy criteria** under which ~~access~~ **open public download** is restricted ~~(e.g., HIPAA, sensitive taxa). Ref: schema.org sc:conditionsOfAccess.~~ **or gated.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Restricted/sensitive data | Dataset is fully open access with no gated tiers or restricted distribution. |
| FAIR_category |  | Accessible |
| AI_FAIR_metadataCriteria | Provenance/Structural? | Scientific \| Provenance \| Governance |
| subCategory | Security / Privacy | Security & Privacy |
| mappedEML |  | dataset/distribution/access |
| mappedDataCite |  | descriptions/description[@descriptionType="Other"] |
| required | core |  |

### 27. Secure Access Procedure
**Old: Secure Access**  (main line 82)

> ~~The procedure~~ **Dataset provides a formal, documented pathway** for ~~obtaining~~ **vetted researchers to apply for and obtain secure** access ~~when access is conditional or secured. Ref: schema.org sc:conditionsOfAccess.~~ **to restricted data.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Restricted/sensitive data | Dataset is completely open access with no restricted tiers. |
| FAIR_category |  | Accessible |
| AI_FAIR_metadataCriteria | Structural? | Scientific \| Provenance \| Governance |
| subCategory | Security / Privacy | Security & Privacy |
| mappedEML |  | dataset/distribution/access |
| mappedDataCite |  | descriptions/description[@descriptionType="Other"] |
| required | core |  |

### 28. Direct Download Access
**Old: Direct Download**  (main line 69)

> ~~Indicate whether~~ **Dataset provides persistent, direct HTTP/HTTPS download endpoints bypassing interactive web forms** or ~~not file transfer is directly from a single web server to your local device. For instance, a direct download link begins file transfer immediately to local storage rather than opening or displaying a preview in a web browser.~~ **session cookies.**

| column | main | branch |
|---|---|---|
| useCaseCondition |  | Dataset requires strictly gated authorization due to severe legal/privacy constraints. |
| FAIR_category |  | Accessible |
| mappedDataCite |  | relatedIdentifiers/relatedIdentifier[@relationType="IsSupplementedBy"] |
| note |  | [Claude Code inferred: Use-case scope (Condition) = All use cases (was blank)] |
| required | core |  |

### 29. Cloud-Native Storage Access
**Old: Cloud Access**  (main line 74)

> ~~Indicate whetherthe data stored on remote, internet-hosted servers rather than a local hard drive.~~ **Dataset is hosted in cloud-native, object-based storage (e.g., AWS S3, Google Cloud Storage, Azure Blob) supporting direct read.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Large-scale; cloud-hosted | Dataset size is minimal and does not warrant cloud storage distribution. |
| FAIR_category |  | Accessible |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| required | core |  |

### 30. Programmatic API Availability
**Old: API Available**  (main line 70)

> ~~Is there an applicaiton programming interface (API) available that~~ **Dataset** provides a ~~mechanism to enable two software components to communicate with each other.~~ **dedicated Application Programming Interface (API) for automated, granular, or streaming queries.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is a static, small archive where API infrastructure is unnecessary. |
| FAIR_category |  | Accessible |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| required | recommended |  |

### 31. API Architecture Specification
**Old: API Type**  (main line 71)

> ~~APIs are frequently characterized by their access scope~~ **Dataset documentation defines the architectural style and interface protocol of the API** (e.g., ~~Public, Private, Partners - shared with partners with explicit access rights) and architecture (e.g., REST uses standard HTTP methods, GraphQL - a query language allows for requests of exact data needed).~~ **REST, GraphQL, OGC WFS, STAC).**

| column | main | branch |
|---|---|---|
| useCaseCondition | API/large-scale access | No API is provided for the dataset. |
| FAIR_category |  | Accessible \| Interoperable |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedSOSO | sc:distribution/sc:url | sc:distribution/sc:encodingFormat |
| required | core |  |

### 32. API Reference Documentation
**Old: API reference/documentation**  (main line 72)

> ~~link to API~~ **Dataset provides comprehensive, interactive** documentation **(e.g., Swagger/OpenAPI, Postman collection) for its API.**

| column | main | branch |
|---|---|---|
| useCaseCondition | API/large-scale access | No API is provided for the dataset. |
| FAIR_category |  | Accessible \| Interoperable |
| mappedEML |  | dataset/distribution/online |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedCroissant |  | sc:APIReference |
| required | core |  |

### 33. API Rate Limiting Policy
**Old: rate limit**  (main line 73)

> ~~Restriction on how many requests a user or system can repeat an action within a set timeframe (e.g., 100~~ **Dataset** API ~~requests per minute). Rate limits present server overloads, block malicious bot attacks~~ **documentation explicitly specifies rate limits, concurrency quotas,** and ~~web scraping, and ensure fair resource distribution.~~ **request burst allowances.**

| column | main | branch |
|---|---|---|
| useCaseCondition | API/large-scale; agentic/streaming access | No API is provided, or API has no rate limits / operates on local offline instances. |
| FAIR_category |  | Accessible |
| mappedEML |  | dataset/distribution/online |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedSOSO |  | sc:conditionsOfAccess |
| mappedCroissant |  | sc:conditionsOfAccess |
| required | core |  |

### 34. Open and Non-Proprietary Formats
**Old: Open Format**  (main line 76)

> ~~Indicate whether or~~ **Dataset is distributed in open, non-proprietary formats that do** not ~~the file format one that can be used and implemented by anyone without requiring proprietary software.~~ **require licensed commercial software to read.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (applies to all datasets). |
| FAIR_category |  | Accessible \| Interoperable |
| AI_FAIR_metadataCriteria | Structural/Provenance | Structural \| Provenance |
| subCategory | Format accessibility (open, proprietary, etc.) | Format Accessibility |
| required | recommended |  |

### 35. Multi-Format Distribution
**Old: Multiple Formats**  (main line 77)

> ~~Indicate whether or not there are multiple file~~ **Dataset provides alternative distribution** formats **optimized** for ~~the dataset.~~ **diverse use cases (e.g., CSV for inspection, Parquet/Zarr for AI).**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset represents specialized binary media (e.g., raw video) where a single standard container is standard. |
| FAIR_category |  | Accessible |
| subCategory | Format accessibility (open, proprietary, etc.) | Format Accessibility |
| required | recommended |  |

### 36. Machine-Readable Serialization
**Old: Machine-readable Format**  (main line 75)

> ~~Indicate whether or not the~~ **Dataset is serialized in structured, machine-parseable** data ~~are structured so that computers can automatically process, extract, and analyze it without human intervention.~~ **formats rather than presentation-focused layouts.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (core requirement for AI readiness). |
| FAIR_category |  | Interoperable \| Accessible |
| subCategory | Format accessibility (open, proprietary, etc.) | Format Accessibility |
| required | recommended |  |

### 37. Study Design Typology
**Old: Is it experimental data**  (main line 62)

> ~~Whether~~ **Dataset metadata classifies** the ~~data arose~~ **study design type, e.g., whether observations originate** from ~~a designed experiment (vs~~ **manipulative experimental setups or** observational ~~collection), which may drive selection bias. Ref: EML dataset/methods/methodStep; schema.org sc:measurementTechnique.~~ **field surveys, or some other study design type.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Experimental data | Never NA (applies to all ecological datasets). |
| FAIR_category |  | Reusable |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| required | core |  |

### 38. Experimental Factor Specification
**Old: if yes, design description**  (main line 63)

> ~~Description of the~~ **Dataset documentation details** experimental ~~design: treatments, controls,~~ **factors, treatment levels, control structures,** and ~~units of observation. Ref: EML dataset/methods/methodStep; schema.org sc:measurementTechnique.~~ **replication design.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Experimental data | Dataset originates from non-manipulative, observational field surveys. |
| FAIR_category |  | Reusable |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| required | core |  |

### 39. Data Modality and Origin Type
**Old: Data Source Type**  (main line 36)

> ~~origins from which data is collected, processed,~~ **Dataset metadata classifies the operational modality** and ~~used for analysis or reporting - e.g., databases, APIs, flat files, streaming data, rss feeds, social media, web scraping~~ **collection origin (e.g., sensor telemetry, satellite, field survey, API).**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - esp. Derived & API-harvested | Never NA (applies to all datasets). |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Structural/Provenance | Structural \| Provenance |
| subCategory | collection | Collection |
| required | core |  |

### 40. Observation Temporal Extent
**Old: date created observed in the field** (primary)  (main line 24)

> ~~Collection/observation~~ **Dataset metadata specifies the precise** date ~~(might be~~ **or date** range **during which field observations** or ~~sampling period) of the source.~~ **raw measurements were collected.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is purely synthetic or algorithmic with no temporal observation anchor. |
| FAIR_category |  | Findable \| Reusable |
| AI_FAIR_metadataCriteria | Provenance/scientific | Scientific \| Provenance |
| mappedEML | dataset/pubDate | dataset/coverage/temporalCoverage |
| mappedDataCite | dates/date[@dateType="Created"] | dates/date[@dateType="Collected"] |
| mappedSOSO | sc:dateCreated | sc:temporalCoverage |
| mappedCroissant | sc:dateCreated | sc:temporalCoverage |
| croissantScope | croissant-partial | croissant-native |
| note | Should this be created or published? SR: this term was flagged as ambiguous in the feedback document This gets at a versioning concern: ongoing curation, e.g., GBIF snapshots or NEON collections. Would need download date (especially for data that is constantly updated) and release/version date ("creation" takes time) | Should this be created or published? SR: this term was flagged as ambiguous in the feedback document This gets at a versioning concern: ongoing curation, e.g., GBIF snapshots or NEON collections. Would need download date (especially for data that is constantly updated) and release/version date ("creation" takes time)  Use-case: For purposes of initial browsing, value judgment of use -- collection date would be most meaningful (over digitization or publication date) for an ecologist Could be collection date range (or observation dates) |
| required | core |  |

**Old: collection date or date range** (merged in)  (main line 35)

> OLD: Date (or date range in which) the data was collected

### 41. Observation Timestamp Precision
*New item, no counterpart on main.*

> Dataset documents timestamps (including UTC offset) for every individual observation event.

### 42. Operational Event Logging and Context
**Old: Action and timestamp taken towards observation**  (main line 102)

> ~~The~~ **Dataset captures** messages, operations, actors, preferences, and context that led to a given data point (CARE provenance). Ref: IEEE ~~CARE; EML dataset/methods/methodStep; schema.org sc:measurementTechnique.~~ **CARE**

| column | main | branch |
|---|---|---|
| useCaseCondition | Governed/CARE; provenance graphs | Observational protocol consists of passive, single-instant records with no intermediate operational actions. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance | Provenance \| Governance |
| subCategory | Collection-authorization/guide | Collection |
| required | core |  |

### 43. Sensor and Instrument Metadata
**Old: Sensor Metadata (link)**  (main line 40)

> ~~contextual data that describes how, when,~~ **Dataset provides detailed instrument calibrations, hardware specifications,** and ~~where~~ sensor ~~data was collected~~ **firmware metadata.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Sensor/instrument (camera trap, drone, bioacoustics, telemetry, remote sensing) | Dataset was generated through human manual observation or non-sensor collection methods. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Structural | Structural \| Scientific |
| subCategory | instrumentation | Instrumentation |
| required | core |  |

### 44. Quantitative Resolution Metrics
**Old: resolution information (quant...)**  (main line 41)

> ~~Quantitative~~ **Dataset specifies quantitative** spatial, temporal, **radiometric,** or ~~measurement resolution of the data~~ **spectral resolutions** (e.g., ~~pixel size /~~ GSD, sampling ~~interval). Ref: EML dataset/methods/sampling; schema.org sc:measurementTechnique.~~ **rate).**

| column | main | branch |
|---|---|---|
| useCaseCondition | Sensor/instrument; Image/Audio/Video; Spatial/remote-sensing | Data have no continuous spatial, temporal, or spectral dimensions. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Structural | Structural \| Scientific |
| subCategory | methods | Methods |
| required | core |  |

### 45. Specimen and Sample Preparation
**Old: (blank item)**  (main line 42)

> **Dataset documents physical sample preparation, preservation techniques, or laboratory extraction protocols.**

| column | main | branch |
|---|---|---|
| useCaseCondition |  | Dataset involves in-situ digital sensors or non-invasive field observations with no physical sample processing. |
| FAIR_category |  | Reusable |
| subCategory | preparation | Preparation |
| note |  | [Claude Code inferred: items = Preparation (was blank)] [Claude Code inferred: Use-case scope (Condition) = All use cases (was blank)] |

### 46. Physical Voucher Deposition and Identifiers
*New item, no counterpart on main.*

> For specimen-derived datasets, metadata links observation records to permanently curated physical vouchers in recognized biorepositories, museums, or herbaria using standardized catalog identifiers.

### 47. Parent Observatory and Program Membership
**Old: Part of larger collection?**  (main line 39)

> ~~Is this part of some larger collection~~ **Dataset metadata defines formal membership in an umbrella observatory network, long-term monitoring program, or standardized dataset series.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset originates from an independent, standalone project unaffiliated with an umbrella program or dataset series. |
| FAIR_category |  | Findable |
| AI_FAIR_metadataCriteria | Provenance/Scientific | Scientific \| Provenance |
| subCategory | collection | Collection |
| croissantScope | croissant-partial | croissant-native |
| required | recommended |  |

### 48. Standardized File Formats
**Old: file format** (primary)  (main line 26)

> **Dataset files are distributed in standard, well-documented** file ~~type(s): PDF, PNG, JPG, tar, etc.~~ **formats with explicit MIME/media types specified in metadata.**

| column | main | branch |
|---|---|---|
| useCaseCondition |  | Never NA (mandatory for all datasets). |
| FAIR_category |  | Interoperable \| Accessible |
| broadCategories | Data structure | Data Structure |
| subCategory | Data format | Data Format |
| mappedEML | dataset/[entityType]/physical/distribution/dataFormat/[textFormat \| externallyDefinedFormat \| binaryRasterFormat] | dataset/[entityType]/physical/distribution/dataFormat |
| note |  | [Claude Code inferred: Use-case scope (Condition) = All use cases (was blank)] |
| required | core |  |

**Old: file format** (merged in)  (main line 32)

> OLD: Media type or file format of the data, preferably as IANA media type

### 49. Dataset Directory Structure
**Old: dataset structure/format** (primary)  (main line 27)

> ~~How is the dataset structured (this could be a~~ **Dataset provides documentation of its internal directory hierarchy, archive layout, and** file ~~tree or description of the collection of files in a flat directory)~~ **organization.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset consists of a single monolithic file requiring no directory hierarchy documentation. |
| FAIR_category |  | Interoperable |
| broadCategories | Data structure | Data Structure |
| subCategory | Data format | Data Format |
| mappedEML | dataset/[entityType]/physical/distribution/dataFormat/[textFormat \| externallyDefinedFormat \| binaryRasterFormat] | dataset/[entityType]/physical |
| required | recommended |  |

**Old: dataset structure/format** (merged in)  (main line 33)

> OLD: Structure/format of the original SOURCE data from which this (derived) dataset was produced. Ref: Croissant cr:RecordSet; schema.org sc:measurementTechnique; EML methods/methodStep. See duplicate note.

### 50. File Instance Inventory
**Old: data instances (file descriptions, e.g., shards)** (primary)  (main line 28)

> ~~per-file descriptions (e.g., list~~ **Dataset metadata includes an itemized inventory describing the contents, record counts, and roles** of ~~CSVs describing what each contains)~~ **individual files or shards.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is composed of a single self-describing data file. |
| FAIR_category |  | Interoperable |
| broadCategories | Data structure | Data Structure |
| subCategory | Data format | Data Format |
| required | recommended |  |

**Old: data instances (file descriptions, e.g., shards)** (merged in)  (main line 34)

> OLD: File/shard descriptions of the original SOURCE data. Ref: Croissant cr:FileObject / cr:FileSet; EML methods/methodStep. See duplicate note.

### 51. Relational Data Architecture
**Old: Data organization**  (main line 29)

> ~~How records, files,~~ **Dataset documentation defines relational schemas, primary/foreign keys,** and ~~assets are organized and relate to one another (tabular tables, image directories, sharded archives). Ref: Croissant cr:RecordSet / cr:FileObject / cr:FileSet; schema.org sc:distribution.~~ **linkages between multiple tables or modalities.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is a single flat table or single-modality file with no relational dependencies. |
| FAIR_category |  | Interoperable |
| broadCategories | Data structure | Data Structure |
| subCategory | Data organization | Data Organization |
| required | recommended |  |

### 52. Data Dictionary and Codebook
**Old: Data Dictionary / Codebook**  (main line 13)

> ~~A structured listing that defines every variable/field: name,~~ **Dataset provides a comprehensive** data ~~type, units, allowed values,~~ **dictionary defining all variables, column headers, data types, valid ranges,** and ~~definition. Ref: schema.org sc:variableMeasured; Croissant cr:RecordSet/cr:field; EML dataset/dataTable/attributeList; DataCite description[TechnicalInfo].~~ **units.**

| column | main | branch |
|---|---|---|
| useCaseCondition |  | Dataset contains only unstructured binary media with no tabular metadata or records. |
| FAIR_category |  | Interoperable \| Reusable |
| AI_FAIR_metadataCriteria | structural/scientific | Structural \| Scientific |
| note | proposed definition generated by Claude | proposed definition generated by Claude [Claude Code inferred: Use-case scope (Condition) = All use cases (was blank)] |
| required | core |  |

### 53. Feature Attribute Specification
**Old: Features**  (main line 30)

> ~~EML attributes~~ **Dataset metadata specifies individual feature attributes, measurement variables, and target columns.**

| column | main | branch |
|---|---|---|
| useCaseCondition |  | Dataset consists solely of unannotated raw media files. |
| FAIR_category |  | Interoperable |
| AI_FAIR_metadataCriteria | Structural/Scientific | Structural \| Scientific |
| broadCategories | Data structure | Data Structure |
| note | e.g., metadata columns (taxonomy, age, location, etc.) | e.g., metadata columns (taxonomy, age, location, etc.) [Claude Code inferred: Use-case scope (Condition) = All use cases (was blank)] |
| required | core |  |

### 54. Standardized Measurement Units
**Old: Unit Consistency**  (main line 44)

> ~~Indicate whether data values are provided in community-accepted~~ **All quantitative variables have explicitly defined, community-standardized measurement** units ~~for all variables, and whether these units are described in the metadata. Units standardized and documented.~~ **(e.g., SI units, UCUM).**

| column | main | branch |
|---|---|---|
| useCaseCondition | Tabular; quantitative measurements | Dataset contains purely categorical, binary, or qualitative features with no physical measurements. |
| FAIR_category |  | Interoperable \| Reusable |
| AI_FAIR_metadataCriteria | Structural/Scientific | Structural \| Scientific |
| subCategory | Correction/standardization of values | Correction & Standardization |
| required | core |  |

### 55. Natural Language Specification
**Old: Language (for text data - IO)**  (main line 10)

> ~~Croissant:~~ **Dataset metadata specifies the natural language(s) of textual features and annotations using standard** language **tags.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Text/NLP (textual data) | Dataset contains no textual features, captions, or natural language attributes. |
| FAIR_category |  | Interoperable |
| AI_FAIR_metadataCriteria | structural (only needed for NLP) | Structural |
| subCategory | Data description | Data Description |
| croissantScope | croissant-partial | croissant-native |
| note |  | Sourced from the Imageomics dataset card checklist. |
| required | core |  |

### 56. Technical and Storage Specifications
**Old: Technical specs**  (main line 31)

> ~~Size of files or subsets (e.g., train/test splits, group vs individual specimen images), size of overall dataset~~ **Dataset metadata details technical storage specifications, including total compressed archive size, uncompressed on-disk footprint, total file/record counts, and memory (RAM) requirements.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - esp. large-scale/sharded | Never NA (mandatory baseline structural metadata for all datasets). |
| FAIR_category |  | Interoperable |
| broadCategories | Data structure | Data Structure |
| subCategory | Technical specs | Technical Specs |
| required | recommended |  |

### 57. Machine Ingestion Readiness
**Old: Is machine ready? (IO/ESIP)**  (main line 7)

> ~~All~~ **Dataset** structural ~~fields are filled in and then it is machine ready for the specified tasks. data can be ingested into a pipeline, does not guarantee scientific validity~~ **packaging conforms to standardized specifications enabling automated programmatic ingestion.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (applies to all AI-pipeline datasets). |
| FAIR_category |  | Interoperable |
| AI_FAIR_metadataCriteria | structural | Structural |
| subCategory | Data description | Data Description |
| mappedEML |  | dataset/methods/qualityControl |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedSOSO |  | sc:conformsTo |
| note | SR: this term was flagged as ambiguous in the feedback document EC: this requires discussion: do we want to include, and if so, how do we answer this? the Croissant "conformsTo" would seem to be usable for saying it follows our standard, so perhaps we could define a measure of compliance, but we'd want it to be pretty intuitive. We've discussed "machine ready" or AI-Ready as being ready to insert directly to an ML pipeline, but needs are still use-case specific.  ES: should we make an additional field for ML use case or pipeline that the dataset is "ready" for? | SR: this term was flagged as ambiguous in the feedback document EC: this requires discussion: do we want to include, and if so, how do we answer this? the Croissant "conformsTo" would seem to be usable for saying it follows our standard, so perhaps we could define a measure of compliance, but we'd want it to be pretty intuitive. We've discussed "machine ready" or AI-Ready as being ready to insert directly to an ML pipeline, but needs are still use-case specific.  ES: should we make an additional field for ML use case or pipeline that the dataset is "ready" for?  Sourced from the Imageomics dataset card checklist and the ESIP AI-readiness checklist, v1.0. |
| required | auto |  |

### 58. Curation and Filtering Rationale
**Old: Curation Rationale**  (main line 38)

> ~~Why was this dataset created~~ **Dataset documentation describes the criteria, thresholds, and rationale used to curate, filter, or subsample the data.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset represents a raw, uncurated, unfiltered census or sensor dump. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Provenance | Scientific \| Provenance |
| subCategory | collection | Collection |
| required | recommended |  |

### 59. Outlier Detection and Filtering
**Old: Outlier removal**  (main line 49)

> ~~Indicate whether outliers have been removed from the data~~ **Dataset documents statistical criteria, automated algorithms, or manual rules used to detect** and ~~how.~~ **remove outliers.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Tabular; quantitative measurements | No outlier filtering was performed; raw observational distributions are retained unmodified. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Structural | Structural \| Scientific |
| subCategory | Outlier removal | Outlier Removal |
| required | core |  |

### 60. Spatial Gridding and Interpolation
**Old: Data Gridding**  (main line 43)

> ~~Data~~ **Dataset specifies spatial** gridding ~~refers to two entirely distinct concepts: geospatial/scientific~~ **algorithms,** interpolation ~~(converting scattered measurements into continuous surfaces)~~ **methods, coordinate projection,** and ~~software engineering (using distributed systems or UI tables to process and display massive datasets)~~ **cell dimension parameters.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Spatial/remote-sensing; gridded products | Dataset contains vector points, unstructured multimedia, or non-spatial tabular data. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Structural/Scientific | Structural \| Scientific |
| subCategory | Correction/standardization of values | Correction & Standardization |
| required | core |  |

### 61. Missing Data Imputation Status
**Old: Have null values/gaps been filled? (ESIP)**  (main line 46)

> ~~Indicate~~ **Dataset metadata explicitly declares** whether missing ~~data values~~ **values, gaps, or dropouts** have been ~~filled.~~ **imputed or left as nulls.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Time-series; continuous/gridded | Dataset has zero missing observations across the entire collection. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Structural/Scientific | Structural \| Scientific |
| subCategory | Gaps filled | Gaps Filled |
| note |  | Sourced from the ESIP AI-readiness checklist, v1.0. |
| required | core |  |

### 62. Gap-Filling Methodology
**Old: Is the gapfilling method described?**  (main line 47)

> ~~If data are gapfilled, indicate~~ **Dataset documentation describes** the ~~method~~ **mathematical, statistical, or machine learning methodology** used ~~(interpolation, compositing, sensor substitution, model-based, etc.)~~ **for gap imputation.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Time-series; continuous/gridded | No gap filling or value imputation was performed on the dataset. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Structural/Scientific | Structural \| Scientific |
| subCategory | Gaps filled | Gaps Filled |
| required | core |  |

### 63. Annotation and Labeling Protocol
**Old: Labeling/re-labeling**  (main line 48)

> ~~Indicate whether the data are labeled,~~ **Dataset documents target label taxonomy, annotation protocols, curator expertise,** and ~~if so what features, entities, or concepts were labeled.~~ **quality control consensus methods.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Supervised-ML; annotated/labeled data | Dataset is purely unannotated, self-supervised, or unsupervised raw telemetry. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific | Scientific \| Provenance |
| subCategory | Labeling/re-labeling | Labeling & Annotation |
| required | core |  |

### 64. Machine Learning Data Splits
**Old: Splits**  (main line 50)

> ~~Are there train/val/test~~ **Dataset provides pre-partitioned train, validation, and test** splits ~~and how are they defined~~ **(or cross-validation folds) with explicit stratification protocols designed to prevent spatial, temporal, or taxonomic data leakage.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Supervised-ML (train/val/test) | Dataset is intended exclusively for unsupervised pre-training, descriptive statistical ecology, or exploratory analysis where formal evaluation splits do not apply. |
| FAIR_category |  | Interoperable \| Reusable |
| AI_FAIR_metadataCriteria | Structural/Scientific | Structural \| Scientific |
| croissantScope | croissant-partial | croissant-native |
| required | core |  |

### 65. Dataset Completeness Verification
**Old: is it finished? does it have all expected information?**  (main line 51)

> ~~Indicate whether the dataset is complete. If true,~~ **Dataset documentation provides a quantitative audit verifying that** all ~~expected values or observations~~ **planned sampling events, observation records, spatial grids, and media files** are ~~present. If false, new~~ **accounted for, with any missing** data ~~will be added in the future.~~ **explicitly quantified.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (applies to all datasets). |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Structural/Scientific | Structural \| Scientific |
| mappedSOSO |  | sc:description |
| mappedCroissant |  | sc:description |
| required | recommended |  |

### 66. Quality Assurance Maturity Level
**Old: have all required quality checks been completed?** (primary)  (main line 52)

> ~~Indicate whether the dataset has had a full quality assurance and quality control protocol applied. True for complete QA/QC and False for incomplete.~~ **Dataset specifies its Quality Assurance / Quality Control (QA/QC) maturity level (e.g., raw, automated QA, expert curated).**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - esp. quality-controlled products | Never NA (mandatory for evaluating scientific reliability). |
| FAIR_category |  | Reusable |
| mappedSOSO |  | sc:measurementTechnique |
| mappedCroissant |  | sc:measurementTechnique |
| required | core |  |

**Old: real-time vs quality-controlled (raw vs processed)** (merged in)  (main line 57)

> OLD: Are the data raw, or provided with minimal quality control, or have they been rigorously quality controlled.

**Old: quality procedures** (merged in)  (main line 55)

> OLD: Documented quality-assurance / quality-control procedures applied to the data. Ref: EML dataset/methods/methodStep or qualityControl; DataCite description[Other]. See duplicate note.

### 67. Controlled Vocabulary Alignment
**Old: controlled vocabulary**  (main line 54)

> ~~Indicate whether categorical variables are populated with terms from a~~ **Categorical attributes and taxonomic descriptors adhere to standard** controlled ~~vocabulary.~~ **vocabularies and domain ontologies.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - esp. categorical/taxonomic data | Dataset contains no categorical, thematic, or taxonomic fields. |
| FAIR_category |  | Interoperable |
| AI_FAIR_metadataCriteria | Scientific/Structural | Structural |
| croissantScope | croissant-partial | croissant-native |
| required | recommended |  |

### 68. Peer Review and Expert Curation
**Old: peer review**  (main line 56)

> ~~Have~~ **Dataset metadata indicates whether** the data ~~been reviewed by a~~ **payload and metadata have undergone formal** peer ~~researcher~~ **review** or ~~a data curator?~~ **expert editorial curation.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - curated/published data | Dataset is an uncurated preliminary pre-release or streaming telemetry stream. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Provenance | Scientific \| Provenance |
| mappedEML |  | dataset/project |
| mappedSOSO |  | sc:review |
| mappedCroissant |  | sc:review |
| required | core |  |

### 69. Update Frequency and Cadence
**Old: timeliness of data?**  (main line 58)

> ~~Frequency with which new~~ **Dataset metadata explicitly declares the maintenance policy, versioning schedule, and expected frequency of future** data ~~will be added.~~ **releases or additions.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Time-series; versioned/streaming | Never NA (even static/completed datasets must declare their status as closed/static). |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Structural | Structural \| Scientific |
| required | core |  |

### 70. Dataset Integrity Checksums
**Old: checksums (of full, images, etc.)**  (main line 96)

> ~~Checksums~~ **Dataset metadata provides cryptographic checksums** (e.g., ~~SHA-256)~~ **SHA-256, MD5)** for ~~the full dataset and/or its components (e.g., image archives). Ref: Croissant cr:FileObject/sc:sha256; EML physical/authentication.~~ **all downloadable data files and media archives.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (essential for verifying data transmission integrity). |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance/Structural | Structural \| Provenance |
| mappedEML | dataset/methods/methodStep/dataSource/[entityType]/physical/authentication | dataset/[entityType]/physical/authentication |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedSOSO |  | sc:distribution/sc:sha256 |
| required | recommended |  |

### 71. Source Data Producer Attribution
**Old: Source Data Producers**  (main line 91)

> ~~The people/organizations who produced the original source dataset(s). Ref: schema.org sc:isBasedOn/sc:creator; Croissant cr:source; DataCite contributor[DataCollector].~~ **Derived or compiled datasets explicitly attribute all upstream data collector institutions, observatories, and producers.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Derived/compiled datasets | Dataset is primary data collected directly by the authoring team. |
| FAIR_category |  | Reusable |
| subCategory | Derived dataset? | Derived Dataset |
| required | core |  |

### 72. Upstream Source Attribution and DOIs
**Old: citation of subsumed datasets** (primary)  (main line 92)

> ~~Full citation(s) for the original dataset(s) incorporated into this one. Authoritative mechanism: DataCite relatedItems[relationType=IsDerivedFrom, relatedItemType=Dataset] -- embeds title/creators/year inline for sources WITHOUT a DOI --~~ **Derived** or ~~relatedIdentifiers[IsDerivedFrom] when a DOI exists. Also EML dataset/literatureCited; schema.org sc:isBasedOn; Croissant cr:source. Precedent: GBIF derived-dataset DOIs.~~ **compiled datasets explicitly enumerate and cite all constituent source datasets using formal bibliographic references and persistent identifiers (DOIs/PIDs).**

| column | main | branch |
|---|---|---|
| useCaseCondition | Derived/compiled datasets | Dataset consists exclusively of primary raw observations collected directly by the authoring team. |
| FAIR_category |  | Findable \| Reusable |
| broadCategories | Provenance | Source Data |
| subCategory | Derived dataset? | Collection |
| mappedEML | dataset/literatureCited | dataset/methods/methodStep/dataSource |
| croissantScope | croissant-partial | croissant-native |
| note | proposed definition generated by Claude   Citation (bibtex) for original dataset(s) | GM: I believe this would be provided in the Provenance DOI item |
| required | core |  |

**Old: Source data DOI** (merged in)  (main line 93)

> OLD: Digital object identifier (DOI) for the source dataset used to derive this dataset.

**Old: Source Data / Data Source** (merged in)  (main line 37)

> OLD: the specific data source, URL, other identifier -- specifically linkage to the source

**Old: Data Source** (merged in)  (main line 18)

> OLD: List of constituent sources or Original Data

### 73. Source Data Cryptographic Checksums
**Old: Source data checksums**  (main line 94)

> ~~Checksums~~ **Derived datasets provide cryptographic checksums** (e.g., SHA-256) of ~~the~~ **raw** source ~~data package or its constituent files, for integrity verification of derived datasets. Ref: Croissant cr:FileObject/sc:sha256; EML physical/authentication.~~ **archives to verify provenance integrity.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Derived/compiled datasets | Dataset is primary raw data, or source data were acquired via streaming/dynamic API queries. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance/Structural | Structural \| Provenance |
| subCategory | Derived dataset? | Derived Dataset |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedSOSO |  | sc:distribution/sc:sha256 |
| croissantScope | croissant-partial | croissant-native |
| required | core |  |

### 74. Data Provenance Traceability
**Old: Provenance Tracking**  (main line 90)

> ~~Link(s) to the source dataset(s) from which this dataset is derived, establishing traceability. Authority: DataCite relatedIdentifiers[IsDerivedFrom] for sources with a DOI; relatedItems[IsDerivedFrom] for sources without one. Also schema.org sc:isBasedOn; Croissant cr:source; PROV-O.~~ **Dataset documentation tracks complete provenance history and data processing transformation graphs.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Derived/compiled datasets | Dataset represents primary, unmanipulated raw sensor or field observations. |
| FAIR_category |  | Reusable \| Findable |
| subCategory | Derived dataset? | Derived Dataset |
| required | core |  |

### 75. Processing Environment and Software
**Old: (blank item)**  (main line 97)

> **Dataset documentation specifies exact software environments, library versions, and processing platforms used to prepare data.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Processed/derived data | Raw, unmanipulated field observations requiring no computational processing. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance/Structural | Structural \| Provenance |
| subCategory | Processing platform/software | Processing Platform & Software |
| mappedEML | dataset/methods/methodStep/dataSource/methods/methodStep/software | dataset/methods/methodStep/software |
| note |  | [Claude Code inferred: items = Processing platform/software (was blank)] |
| required | core |  |

### 76. Source Lineage Traceability
**Old: Is traceable**  (main line 9)

> ~~Whether the dataset's origin can be followed back~~ **Dataset metadata establishes an unbroken, machine-actionable provenance graph linking derived data products** to ~~its source(s) via persistent identifiers, forming an unbroken provenance chain. Authority: DataCite Metadata Schema 4.6 -- relatedIdentifiers[IsDerivedFrom] (sources with a DOI) and relatedItems[IsDerivedFrom] (sources without a DOI). Also schema.org sc:isBasedOn; Croissant cr:source; PROV-O.~~ **raw inputs through recorded transformation steps.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset consists solely of primary raw field observations requiring no upstream data transformation. |
| FAIR_category |  | Findable \| Reusable |
| AI_FAIR_metadataCriteria | provenance | Provenance |
| subCategory | Data description | Data Description |
| mappedEML |  | dataset/methods/methodStep/dataSource |
| mappedDataCite |  | relatedIdentifiers/relatedIdentifier[@relationType="IsDerivedFrom"] |
| mappedSOSO |  | sc:isBasedOn |
| mappedCroissant |  | cr:source |
| croissantScope | oos->extension | croissant-native |
| required | auto |  |

### 77. Data Custody and Storage Provenance
**Old: Storage Conditions**  (main line 98)

> ~~The~~ **Dataset metadata documents the** origin **storage** point of ~~already~~ **the** generated ~~data and details about~~ **data, its custodial history,** its movement **across systems or repositories,** and ~~location of~~ **its current jurisdictional/cloud** storage **locations.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Governed/CARE; physical specimens | Dataset was generated, deposited, and hosted entirely within a single primary open repository with no prior movements, third-party custody, or sovereign storage constraints. |
| FAIR_category |  | Reusable \| Accessible |
| AI_FAIR_metadataCriteria | Provenance/Structural | Provenance \| Governance |
| broadCategories | Governance | Provenance |
| subCategory |  | Data Custody & CARE Provenance |
| mappedEML |  | dataset/methods/methodStep |
| mappedDataCite |  | descriptions/description[@descriptionType="Other"] |
| mappedSOSO |  | sc:spatialCoverage |
| mappedCroissant |  | sc:provider |
| required | core |  |

### 78. Documented Task Readiness
**Old: Is task ready (list of tasks)**  (main line 8)

> ~~List of~~ **Dataset documentation explicitly enumerates the specific computational, analytical, or machine learning** tasks **(e.g., Species Distribution Modeling, object detection, bioacoustic classification)** for which **the** dataset is ~~machine-ready~~ **structured, formatted, and verified, mapped to standard ML task taxonomies where applicable.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is released strictly as an uncurated raw archive with no pre-configured or verified computational tasks. |
| FAIR_category |  | Interoperable \| Reusable |
| AI_FAIR_metadataCriteria | scientific + structural | Structural \| Scientific |
| subCategory | Data description | Data Description |
| mappedEML |  | dataset/purpose |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedSOSO |  | sc:educationalUse |
| mappedCroissant | is a task defined in sc:educationalUse? | cr:RecordSet |
| required | auto |  |

### 79. Baseline Model Benchmarks
**Old: Supported Tasks and Leaderboards**  (main line 64)

> ~~Machine Learning tasks to which~~ **Dataset documentation reports baseline machine learning model performance metrics, standardized evaluation protocols, and reproducible benchmark scores for** the ~~dataset is suited Leaderboard: Model eval results across tasks~~ **documented tasks.**

| column | main | branch |
|---|---|---|
| useCaseCondition | Supervised-ML; all use cases | Dataset is a foundational data release without established baseline model benchmarks. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Structural | Structural \| Scientific |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedDataCite |  | descriptions/description[@descriptionType="TechnicalInfo"] |
| mappedSOSO |  | sc:workExample |
| mappedCroissant |  | sc:workExample |
| required | recommended |  |

### 80. Recommended Use Guidelines
**Old: Usage Guidelines - Recommendations**  (main line 65)

> ~~Recommended use (i.e., types of taks this data may be well suited for)~~ **Dataset documentation provides prescriptive recommendations and best practices for optimal model training and ecological inference.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is a raw reference archive with no domain-specific modeling recommendations. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Scientific/Structural | Structural \| Scientific |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedSOSO |  | sc:description |
| mappedCroissant |  | sc:description |
| required | recommended |  |

### 81. Example Code
**Old: Example Code (can be pointer to repo)**  (main line 16)

> ~~Runnable~~ **Dataset provides runnable** code **snippets** or ~~commands showing how to load, install, or transform the dataset. Ref: DataCite relatedIdentifier[IsSupplementedBy]. No native schema.org/Croissant term.~~ **quickstart instructions demonstrating programmatic data access, loading, and batch processing.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All - programmatic/ML use | Dataset requires no programmatic loading scripts (standard single CSV with trivial parsing). |
| FAIR_category |  | Reusable \| Accessible |
| AI_FAIR_metadataCriteria | structural | Structural |
| mappedEML |  | dataset/methods/methodStep/software |
| mappedSOSO |  | sc:workExample |
| mappedCroissant |  | sc:workExample |
| required | core |  |

### 82. Known Dataset Biases
**Old: Bias**  (main line 59)

> ~~Known biases in how the data were selected~~ **Dataset documentation provides an explicit analysis of known sampling, taxonomic, spatial, temporal,** or ~~collected (geographic, seasonal, observer, or class-imbalance bias). Ref: freeform in EML dataset/introduction; DataCite description[Other]. No structured term (extension candidate).~~ **detection biases.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory for scientific and AI reliability). |
| FAIR_category |  | Reusable |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedSOSO |  | sc:description |
| mappedCroissant |  | sc:description |
| required | recommended |  |

### 83. Model Reuse Risks
**Old: Risks**  (main line 60)

> ~~Known~~ **Dataset documentation identifies specific** risks ~~of reuse that could lead to misguided conclusions (e.g., potential mislabeling). Ref: EML dataset/introduction; DataCite description[Other]. Extension candidate.~~ **and failure modes associated with downstream model deployment.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (mandatory for AI readiness assessment). |
| FAIR_category |  | Reusable |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedSOSO |  | sc:description |
| mappedCroissant |  | sc:description |
| required | recommended |  |

### 84. Dataset Limitations
**Old: Limitations**  (main line 61)

> ~~Known limitations of the dataset (coverage gaps, information not collected). Ref: EML dataset/introduction; DataCite description[Other]. Extension candidate.~~ **Dataset documentation specifies operational, environmental, and analytical boundaries beyond which data are invalid.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (applies to all datasets). |
| FAIR_category |  | Reusable |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedSOSO |  | sc:description |
| mappedCroissant |  | sc:description |
| required | recommended |  |

### 85. AI Model Heritage and Precedent
**Old: AI/ML Usage History**  (main line 66)

> ~~Record of~~ **Dataset metadata tracks** prior ~~AI/ML use of~~ **AI architectures, foundation models, or pre-training pipelines that have utilized** the ~~dataset (models trained or benchmarked on it). Ref: schema.org sc:citation; DataCite relatedIdentifier[IsCitedBy].~~ **data.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset has not previously been used to train or evaluate machine learning models. |
| FAIR_category |  | Reusable |
| AI_FAIR_metadataCriteria | Provenance/Scientific | Scientific \| Provenance |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedEML |  | dataset/literatureCited |
| required | recommended |  |

### 86. Out-of-Scope Applications
**Old: Usage Recommendations: Out-of-Scope**  (main line 67)

> ~~Specific tasks this data should not be used for~~ **Dataset documentation explicitly defines prohibited, out-of-scope, or scientifically inappropriate AI applications.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is a raw reference archive with no domain-specific modeling recommendations. |
| FAIR_category |  | Reusable |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedSOSO |  | sc:description |
| mappedCroissant |  | sc:description |
| required | recommended |  |

### 87. Companion and Peer Dataset Linkages
**Old: Related dataset (IO)**  (main line 19)

> ~~Another dataset~~ **Dataset metadata provides persistent links to complementary sibling datasets, multimodal companion packages, or spatial/temporal extensions within the same study (i.e.,** related ~~to this one (e.g., a parent collection or a dataset this is part of), linked by identifier. Ref: schema.org sc:isPartOf; Croissant sc:isPartOf; DataCite relatedIdentifier[References].~~ **datasets).**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is fully self-contained with no external companion, sibling, or extension datasets. |
| FAIR_category |  | Findable \| Reusable |
| AI_FAIR_metadataCriteria | Provenance/Scientific | Scientific \| Provenance |
| mappedEML |  | dataset/project;dataset/series |
| note | proposed definition generated by Claude  e.g., derived from or uses | proposed definition generated by Claude  e.g., derived from or uses  Use-case: knowledge web/ontology - should be auto-generated as datasets using/building on the data compared to the original source  Sourced from the Imageomics dataset card checklist. |
| required | auto |  |

### 88. Downstream Literature Citations
**Old: Related paper (cited by?) (IO)**  (main line 20)

> ~~A publication~~ **Dataset metadata or landing page tracks downstream publications** that ~~cites~~ **utilize, benchmark,** or ~~uses this dataset (distinct from~~ **cite** the ~~paper that describes it). Ref: DataCite relatedIdentifier[IsCitedBy]; schema.org sc:citation.~~ **dataset.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Dataset is newly published and has no downstream citations to date. |
| FAIR_category |  | Findable \| Reusable |
| AI_FAIR_metadataCriteria |  | Scientific \| Provenance |
| mappedEML |  | dataset/literatureCited |
| mappedSOSO |  | sc:citation |
| mappedCroissant |  | sc:citation |
| note | proposed definition generated by Claude  This also has a HF key linkage on the side panel, though I'm not sure that's where this originally came from | proposed definition generated by Claude  This also has a HF key linkage on the side panel, though I'm not sure that's where this originally came from  Use-case: knowledge web/ontology - should be auto-generated as papers citing the data compared to one describing it (e.g., dataset descriptor)  Sourced from the Imageomics dataset card checklist. |
| required | auto |  |

### 89. Issue Reporting Channel
**Old: Reporting Issues**  (main line 68)

> ~~sc: discussionURL works with alternate contact email~~ **Dataset provides an actionable communication channel or issue tracker for reporting data errors, label noise, or bugs.**

| column | main | branch |
|---|---|---|
| useCaseCondition | All use cases | Never NA (essential for community maintenance). |
| FAIR_category |  | Reusable |
| broadCategories | Guidance & Recommendations | Guidance and Recommendations |
| mappedEML |  | dataset/contact |
| mappedDataCite |  | contributors/contributor[@contributorType="ContactPerson"] |
| croissantScope | croissant-partial | croissant-native |
| required | recommended |  |
