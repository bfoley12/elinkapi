# Changelog

## 0.3.1
- updated package name to elinkapi (from ostiapi)
- numerous README updates
- fix bad request vs. validation exception errors

## 0.3.2
- fix issues with media API return issues
- allow optional URL and TITLE parameters for POST and PUT on media
- update usage license to BSD-3
- add public github URL locations

## 0.3.3
- fix reserve DOI to properly return a single record response
- dependency updates

## 0.3.4
- changed other_information default typing to list
- update number of dependencies for CVEs
- fix issues with license classifier references

## 0.3.5 - 05/22/2024
- added support for ROR ID to affiliations and organizations, with regular-expression-based validation rules
- added new Person Affiliation class to support ROR ID
- deprecated ValidationException in favor of more general support for BadRequestException consolidation
- cleaned up various error messages and conditions
- removed URL from media upload API, migrating to site_url submission via Record endpoints
- fix bug in POST media uploads for files not opening properly
- added Query support for pagination in response to API query_records endpoint
- add documentation README for new Query pagination
- fix various test cases

## 0.3.6 - 09/27/2024
- change date field names: date_metadata_added, date_metadata_updated for consistency
- update requirements to include requests-toolbelt properly, and indicate python >=3.9 versioning
- remove deprecated/legacy product types from Record definition
- modified Person requirements to reflect only type and last_name requirements

## 0.3.7 - 11/7/2024
- maintenance/bugfixes publishing release

## 0.3.8 - 1/8/2025
- change hidden_flag to boolean
- adding new relation types for RelatedIdentifier:
  - BasedOnData
  - Finances
  - HasComment
  - HasDerivation
  - HasReply
  - IsBasedOn
  - IsBasisFor
  - IsCommentOn
  - IsDataBasisFor
  - IsFinancedBy
  - IsRelatedMaterial
  - IsReplyTo
  - IsReviewOf
- adding new contributor types for Person:
  - Chair
  - Reader
  - Reviewer
  - ReviewAssistant
  - ReviewerExternal
  - StatsReviewer
  - Translator

## 0.3.9 - 1/17/2025
- fix issue with Organization identifiers and allowed types

## 0.4.0 - 4/3/2025
- consolidate changes up through E-Link 2 API 2.5.5:
- adding new relationship types for RelatedIdentifier:
  - Collects
  - Compiles
  - HasExpression
  - HasFormat
  - HasManifestation
  - HasManuscript
  - HasPreprint
  - HasRelatedMaterial
  - IsCollectedBy
  - IsDerivedFrom
  - IsDescribedBy (fixed typo)
  - IsExpressionOf
  - IsManifestationOf
  - IsManuscriptOf
  - IsPreprintOf
  - IsPublishedIn
  - IsTranslationOf
- adding new types of RelatedIdentifier:
  - CSTR
  - RRID
- adding attributes to Record for released/completed records:
  - date_released
  - sensitivity_flag

## 0.4.1 - 4/3/2025
- bug fix version

## 0.4.2 - 4/3/2025
- remove obsolete Identifier references
- fix issues with allowable types

## 0.4.3 - 4/21/2025
- support additional media types for media API functions

## 0.4.4 - 5/2/2025
- adding support for individual record DELETE via delete_record()

## 0.4.5 - 5/8/2025
- simplified Query interactions to iterate entire recordset

## 0.4.6 - 5/31/2025
- production URL default (https://www.osti.gov/elink2api/ target)
- update documentation to new production URLs for E-Link release

## 0.4.7 - 6/4/2025
- Adding support for AuditLog information for workflow status transitions
- improve documentation examples, add notes for two environments

## 0.4.8 - 6/5/2025
- **bug** Fix issue with access limitation validation on new records
- **bug** Fix typing of pams_publication_status field

## 0.4.9 - 6/24/2025
- Add legacy access limitation values for validation
- Modify PAMS publication status constants to reflect proper values (int to str)
- Add "process_exceptions" to MediaFile data
- Update to requests dependency (>=2.32.4) to address potential vulnerability
- Support patch methods to update metadata through new endpoints
- Added documentation and explanations to a number of library functions
- Accept dict or keyword arguments for Record argument methods

## 0.5.0 - 7/9/2025
- **Possible breaking change** Moved WorkflowStatus enumeration from Revision subclass to standalone class
- Added documentation for enumerations in README

## 0.5.1 - 7/30/2025
- Made non-required pydantic class attributes "fully Optional" allowing null or None
- Add MM/DD/YYYY as an acceptable "publication_date" format for dict/JSON Record creation
- Fix issue in query results iterating incorrectly
- Adding "examples" to repository containing several sample code examples
- **[Breaking change]** Removed field date_released; replaced by date_first_released and date_last_released
- Fix issue with unexpected list values

## 0.5.2 - 8/8/2025
- Fix issue with revision history WorkflowStatus (github #3)

## 0.5.3 - 9/2/2025
- Fix issue with ROR ID validation regular expression (github #7)
- Add support for datetime.date on publication_date (github #6)
- Consistently support JSON on various PATCH requests
- fix log output issue on examples/details.py

## 0.5.4 - 7/20/2026
- Adding support for automatic retries on API interactions

## 0.5.5 - 11/4/2026
- Adding SCL for Identifiers enumeration

## 0.5.6 - 11/20/2026
- Mitigate potential vulnerability in media POST/PUT endpoints

## Unreleased
Aligns the data models with the published E-Link 2 record schema.

- **[Behavior change]** `AccessLimitation` values are now the API codes (`"UNL"`), not labels (`"Unlimited"`).
  Records returned by the API now parse, and outgoing records serialize the correct codes. Labels remain
  available as each member's `__doc__`. `ILLIM` and `ILUSO` are no longer aliases of each other.
- **[Behavior change]** Models keep fields they do not define (`extra="allow"`) instead of silently dropping
  them, so a fetched record sent back keeps every field E-Link returned. Building a model yourself with an
  undefined field (usually a typo) now emits a `UserWarning`, because that field is sent to E-Link as-is.
- **[Behavior change]** Enums now derive from `StrEnum`, so `str()` and f-strings give the code
  (`str(OrganizationType.SPONSOR) == "SPONSOR"`, previously `"OrganizationType.SPONSOR"`).
- **[Behavior change]** `Organization.identifiers` holds `OrganizationIdentifier` items. `Identifier` instances
  passed to the constructor or `add()` are converted; any other type than AWARD_DOI, CN_DOE or CN_NONDOE is
  rejected, and appending an `Identifier` to the list directly bypasses that conversion.
- `AccessLimitation` moved to `elinkapi.access_limitation`; importing it from `elinkapi` or `elinkapi.record`
  still works.
- `RecordResponse`, `MediaInfo`, `MediaFile`, `AuditLog`, `Revision` and `RevisionComparison` now parse without
  deprecation warnings; `RecordResponse` is still a `Record` subclass.
- **[Behavior change]** The access limitation combination rules (OUO required with ECI, PROT, PAT, LRD and
  PDOUO; CUI alone) are now enforced. They previously never ran.
- Added record fields: `cui_basic_categories`, `cui_specified_categories`, `cui_limited_dissemination_controls`,
  `cui_rel_to`, `cui_display_only`, `conference_title`, `conference_location`, `conference_date`, `dataset_type`,
  `dataset_content`, `descriptors`, `media_embargo_sunset_date`
- Added read-only `RecordResponse` fields: `added_by_email`, `added_by_name`, `added_by_pams_user_id`,
  `edited_by_email`, `edited_by_name`, `edited_by_pams_user_id`, `edit_source`, `source_input_type`,
  `source_edit_type`, `record_category`
- Added `Person.osti_user_id`; `MediaInfo.access_limitations`; `MediaFile.checksum`, `added_by_user_id`,
  `pdf_version`, `pdfa_conformance`, `pdfa_part`, `pdfua_part`
- Added `OrganizationIdentifier` and `OrganizationIdentifierType` (AWARD_DOI, CN_DOE, CN_NONDOE) for SPONSOR
  organization identifiers. `Organization.add()` still accepts an `Identifier` and converts it.
- Added enums `SensitivityFlag` and `DatasetType`; new values `AccessLimitation.USO` and `NAT`;
  `RelatedIdentifierType` IGSN, OTHER, PMCID, URI, UUID, w3id
- `workflow_status`, `sensitivity_flag`, `dataset_type` and `MediaInfo.media_location` are now validated
  against their enums; `ouo_release_date` is now a datetime
- Schema maximum lengths are enforced on record, person, organization, identifier and media fields
- All date fields accept the same formats as `publication_date` (MM/DD/YYYY, MM/DD/YY, YYYY-MM-DD)
- Fixed `RelatedIdentifierType.LISSN` value (was `"LISSIN"`); `RelatedIdentifierRelation.IsReplyTo` added,
  with the misspelled `IsReployTo` kept as an alias
- Fixed `Error` parsing of API error responses: `source` may be an object with a JSON `pointer` (new
  `Error.pointer` property), and unexpected keys no longer raise
- Exported `RecordResponse`, `Contribution`, `CollectionType`, `DatasetType`, `SensitivityFlag`,
  `OrganizationIdentifier` and `OrganizationIdentifierType`
- Vendored the record schema (`tests/data/record-schema.json`), added `scripts/fetch_record_schema.py`, and a
  schema drift test
- **Deprecated, to be removed in 0.7.0** (emit `DeprecationWarning` when used on outgoing records):
  - Record fields: the `pams_*` fields, `monographic_title`, `doe_supported_flag`, `invention_disclosure_flag`,
    `peer_reviewed_flag`; `RecordResponse.hidden_flag`; `MediaFile.added_by` (use `added_by_user_id`) and
    `processing_exceptions`; `MediaInfo.date_valid_start`
  - Enums `PAMSPublicationStatus`, `PAMSPatentStatus`, `PAMSProductSubType`
  - Values: `ProductType.AV`; `OrganizationType.PAMS_TD_INST`; `IdentifierType.AWARD_DOI` (use
    `OrganizationIdentifierType`); `Contribution` ContactPerson, Reader, Researcher, ResearchGroup, Sponsor;
    `RelatedIdentifierType` CSTR, RRID, ISGN; 13 `RelatedIdentifierRelation` values not in the schema
  - Legacy `AccessLimitation` codes AT, SSI, ILLIM, ILUSO, SBIR, STTR warn but remain accepted when
    parsing API responses
