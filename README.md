# Identifier claim audit

This offline tool audits documented ascl-identifier claims against Python source calls. It does not execute the inspected code or require dependencies at runtime.

```text
ascl-validation-claim-audit
```

## Usage

```sh
ascl-validation-claim-audit audit [repo] [--json] [--verbose] [--ignore PREFIX] [--fail-on high|medium]
ascl-validation-claim-audit --version
python3 -m ascl_validation_claim_audit audit [repo]
```

The default root is the current directory. Documentation includes the root README and Markdown under directories named docs; fenced code is excluded and inline code counts. Exact phrases are matched in normalized paragraphs. Python files are parsed without execution; imports, aliases and local shadows are considered. Test-only evidence has medium severity. Findings at the chosen threshold exit 2, errors exit 1, and a passing audit exits 0. Ignore prefixes may be supplied multiple times.

```text
documented-ascl-validation-claim-false
documented-no-ascl-validation-claim-false
```

## Evidence

A call to `idutils.is_ascl` through its imported module or a resolved from-import counts. Calls to the listed generic names through attributes or resolved from-imports also count. A bare unimported function name does not count. The identifier has a literal prefix followed by four digits, a dot, and three or four digits. The predicate applies no Unicode normalization. It is a shape test and does not contact a registry. The tool uses static heuristics, so review findings manually.

## Matched phrases

```text
validate ascl
validates ascl
validating ascl
ascl validation
ascl validations
ascl validator
ascl validation check
ascl check
check ascl
verify ascl
ascl verification
ascl is valid
ascl is invalid
valid ascl
invalid ascl
ascl validity
ascl format validation
validate ascl format
ascl length validation
ascl character validation
is valid ascl
is ascl valid
ascl validation library
ascl validation function
ascl validation tool
checks ascl
checking ascl
verifies ascl
verifying ascl
validate ascl identifier
validates ascl identifier
validating ascl identifier
ascl identifier validation
ascl identifier validations
ascl identifier validator
ascl identifier validation check
ascl identifier check
check ascl identifier
verify ascl identifier
ascl identifier verification
ascl identifier is valid
ascl identifier is invalid
valid ascl identifier
invalid ascl identifier
ascl identifier validity
ascl identifier format validation
validate ascl identifier format
is valid ascl identifier
is ascl identifier valid
ascl identifier validation library
no ascl validation
does not validate ascl
no ascl validator
no ascl validation check
does not support ascl validation
without ascl validation
ascl validation not supported
ascl validation not available
cannot validate ascl
cannot check ascl
does not check ascl
no ascl check
does not verify ascl
no ascl verification
ascl validation not implemented
does not validate ascl format
no ascl identifier validation
does not validate ascl identifier
no ascl identifier validator
ascl identifier validation not supported
cannot validate ascl identifier
does not verify ascl identifier
no ascl identifier verification
ascl identifier validation not implemented
```

```text
ascl
ascl identifier
astrophysics source code library
identifier
year
month
suffix
code
```

## Phrase hazards

```text
validate ascl
```

The bare phrase above can describe a manual runbook step.

```text
ascl validation
```

The bare phrase above can describe a roadmap feature.

```text
ascl validator
```

The bare phrase above can describe a hosted web page.

```text
ascl check
```

The bare phrase above can describe a field-presence lint rule.

```text
check ascl
```

The bare phrase above can describe a manual runbook step.

```text
verify ascl
```

The bare phrase above can describe a visual account confirmation.

```text
ascl validation check
```

The bare phrase above can describe a field-presence check.

```text
valid ascl
```

The bare phrase above can appear as example output.

```text
ascl is valid
```

The bare phrase above can appear as example error text.

```text
ascl is invalid
```

The bare phrase above can name a configuration flag or column.

```text
ascl validity
```

The bare phrase above can describe a format without code.

```text
ascl format validation
```

The bare phrase above can describe a shape-only check.

```text
validate ascl format
```

The bare phrase above can name a specification section.

```text
validate ascl identifier
```

The bare phrase above can describe a manual runbook step.

```text
ascl identifier validation
```

The bare phrase above can describe a manual runbook step.

```text
check ascl identifier
```

The bare phrase above can describe a manual runbook step.

```text
verify ascl identifier
```

The bare phrase above can name a specification section.

```text
ascl identifier check
```

The bare phrase above can name a reference-data checklist item.

```text
ascl identifier validation check
```

The bare phrase above can describe a result from an external platform.

```text
ascl identifier validator
```

The bare phrase above alone names a string without judging it.

```text
ascl
```

The bare phrase above alone does not claim a judgement.

```text
ascl identifier
```

The bare phrase above alone does not claim a judgement.

```text
astrophysics source code library
```

The bare phrase above alone does not claim a judgement.

```text
identifier
```

The bare phrase above alone does not claim a judgement.

```text
year
```

The bare phrase above alone does not claim a judgement.

```text
month
```

The bare phrase above alone does not claim a judgement.

```text
suffix
```

The bare phrase above alone does not claim a judgement.

```text
code
```

The bare phrase above alone does not claim a judgement.

## Limitations

A conversion call builds a landing address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct parse is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

An ISBN call judges a book number string and is not recognised.

An ISSN call judges a serial number string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so any string matching the loose shape passes the shape check.

The year leg accepts any four digits: ascl:9913.001 is accepted.

The month leg is not checked: ascl:2113.001 is accepted.

The suffix accepts three or four digits: ascl:2101.0001 is accepted.

A case-insensitive prefix is accepted: ASCL:2101.001 is accepted.

A mixed-case prefix is accepted: Ascl:2101.001 is accepted.

A bare number fails the shape check: 2101.001 is rejected.

A one-digit suffix fails the shape check: ascl:2101.1 is rejected.

A two-digit suffix fails the shape check: ascl:2101.01 is rejected.

A three-digit year part fails the shape check: ascl:210.001 is rejected.

A five-digit year part fails the shape check: ascl:21011.001 is rejected.

A leading space fails the shape check.

A trailing space fails the shape check.

A trailing newline passes the shape check.

A trailing tab fails the shape check.

A trailing carriage return fails the shape check.

A fullwidth digit fails the shape check.

A trailing double newline fails the shape check.

A space inside the identifier fails the shape check: ascl:2101. 001 is rejected.

A bare DOI fails the shape check: 10.1000/xyz is rejected.

An empty string fails the shape check.

A conversion call never judges: to_url builds a landing address for an ASCL identifier.

A normalizing call never judges: normalize_pid returns its input unchanged for any input.

A normalizing call through normalize_pid returns garbage unchanged for garbage input.

A detection call on an ASCL identifier returns ascl.

A detection call on a DOI returns doi and handle.

A detection call on garbage returns nothing.

An integer input raises an error instead of judging.

A None input raises an error instead of judging.

A bytes input raises an error instead of judging.

A URL call rejects an ASCL identifier and is not recognised.

A Handle call returns no match for an ASCL identifier and is not recognised.

An IRI call accepts every ASCL identifier string and is not recognised.

The predicate returns a match object or None, not a boolean.

The judgement is never whether a record exists.

The shape is fixed: ascl, four digits, a dot, and three or four digits.

An ADS code fails the shape check: 2021ApJ...912...45S is rejected.

A direct regular-expression match is a regex match, not a validation call.

No package on the public index judges this identifier shape.

The predicate does not normalize fullwidth characters and its end anchor accepts one trailing newline. There is no normalize_ascl helper; to_url raises IndexError on garbage or empty input. The identifier is niche and documented claims may be rare. Local matching does not inspect whether the named code exists.

## Differentiation

This audit does not cover fetching an ASCL record over the network (the record-lookup family); reading an ASCL code out of text or a document (the extraction family); resolving an ASCL code into a URL (the resolution family); turning an ASCL code into a landing-page address (the conversion family); checking whether a string is a well-formed digital object identifier string (the doi family); checking whether a string is a well-formed handle-system string (the handle family); checking whether a string is a well-formed archival resource key (the ark family); checking whether a string is a well-formed preprint identifier string (the arxiv family); checking whether a string is a well-formed bare decimal integer string (the pmid family); checking whether a string is a well-formed PubMed Central ID string (the pmcid family); checking whether a string is a well-formed researcher identifier string (the orcid family); checking whether a serial number passes the ISSN check digit (the issn family); checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family); checking whether a URL is well-formed (the url family); checking whether a string is a well-formed ror string (the ror family); checking whether a string is a well-formed virtual authority file identifier string (the viaf family); checking whether a string is a well-formed wikidata identifier string (the wikidata family); checking whether a string is a well-formed integrated authority file identifier string (the gnd family); checking whether a string is a well-formed software-heritage string (the swh family); checking whether a string is a well-formed openalex identifier string (the openalex family); checking whether a string is a well-formed name identifier string (the isni family); checking whether a library identifier string is well-formed (the isil family); checking whether a string is a well-formed text-content string (the istc family); checking whether a string is a well-formed science-resource string (the cstr family); checking whether a string is a well-formed research-resource string (the rrid family); checking whether a string is a well-formed uniform resource name string (the urn family); checking whether a string is a well-formed package url string (the package-url family); checking whether a string is a well-formed ads bibliographic code string (the ads family); checking whether a string is a well-formed life science identifier string (the lsid family); checking whether a string is a well-formed persistent uniform resource locator string (the purl family); checking whether a barcode number string is well-formed (the ean family); checking whether a barcode number string is well-formed (the gtin family); checking whether a card number is well-formed (the credit-card family); checking whether an email address is well-formed (the email family); checking whether a phone number is well-formed (the phone family); checking whether a universally unique identifier string is well-formed (the uuid family); checking whether a string is a well-formed six-letter classification string (the cfi family); checking whether a creditor-reference string is well-formed (the creditor-reference family); reading a classification string out of a document (the classification-code-extraction family); looking a string up by its classification code (the classification-code-lookup family); assigning a new classification code to a string (the classification-code-assignment family); checking whether a string is a well-formed hal identifier string (the hal family). The checking whether input is checked at all (the generic validation family), checking whether a bank account number passes the IBAN check digit (the IBAN-validation family), checking whether a version string is a well-formed semantic version (the semver-validation family), checking whether a hardware address string is well-formed (the MAC-address-validation family), checking whether a business identifier code string is well-formed (the BIC-validation family), checking whether a cron-expression string is well-formed (the cron-expression-validation family), turning a cron-expression string into a human-readable sentence (the cron-expression-description family), checking whether anything runs on a schedule (the scheduled-execution family), checking whether a date string is well-formed (the date-validation family), checking whether a call times out (the timeout family), checking whether a payment is processed (the payment-processing family), reading a card number out of a document (the credit-card-extraction family), checking whether a user is authenticated (the auth family), hashing a password (the password-hashing family), generating a password (the password-generation family), encrypting a PDF (the PDF-encryption family), sending an email (the email-sending family), sending a text message (the SMS-sending family), reading data out of a document (the document-extraction family), scanning a barcode (the barcode-scanning family), checking whether a password is strong (the password-strength family), checking whether a document matches a JSON Schema (the JSON-Schema-validation family), checking whether a domain name is well-formed (the domain-validation family), checking whether an IP address is well-formed (the IP-validation family), parsing JSON (the JSON-parsing family), matching a regular expression (the regex family), parsing a URL (the URL-parsing family), fetching a URL (the URL-fetching family), resolving a domain name (the DNS family), generating a barcode (the barcode-generation family), reading an account number out of a document (the account-extraction family), reading a vehicle identification number out of a document (the VIN-extraction family), decoding a vehicle identification number (the VIN-decoding family), looking up a vehicle identification number's history (the VIN-history-lookup family), checking whether a hex color string is well-formed (the hex-color-validation family), checking whether a chemical registry number string is well-formed (the CASRN-validation family), checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family), checking whether a securities identifier string is well-formed (the ISIN-validation family), looking up a securities identifier's record (the ISIN-record-query family), reading a securities identifier out of a document (the ISIN-extraction family), checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an ASCL identifier), checking whether a device identifier string is well-formed (the IMEI-validation family), checking whether a mobile equipment identifier string is well-formed (the MEID-validation family), checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family), checking whether a music number string is well-formed (the ISMN-validation family), checking whether an audiovisual number string is well-formed (the ISAN-validation family), checking whether a release identifier string is well-formed (the GRid-validation family), checking whether a serial number string is well-formed (the generic-serial-number family), checking whether a financial instrument identifier string is well-formed (the FIGI-validation family), looking up a financial instrument identifier's record (the FIGI-record-query family), reading a financial instrument identifier out of a document (the FIGI-extraction family), checking whether a recording code string is well-formed (the ISRC-validation family), checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family), checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family), checking whether a Tron address string is well-formed (the Tron-address-validation family), checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family), checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family), checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family), checking whether a transaction hash string is well-formed (the transaction-hash-validation family), checking whether a private key string is well-formed (the private-key-validation family), looking up a balance or transactions on a block explorer (the block-explorer family), generating an address (the address-generation family), reading an address out of a document (the address-extraction family), confirming receipt of a payment (the payment-receipt family), reading a spreadsheet (the spreadsheet-reading family), generating a spreadsheet (the spreadsheet-generation family), reading a Word document (the Word-reading family), generating a Word document (the Word-generation family), reading a presentation (the presentation-reading family), generating a presentation (the presentation-generation family), extracting text from a PDF (the PDF-extraction family), generating a PDF (the PDF-generation family), merging PDFs (the PDF-merging family), splitting a PDF (the PDF-splitting family), rotating a PDF (the PDF-rotation family), filling a PDF form (the PDF-form-filling family), watermarking a PDF (the PDF-watermarking family), redacting a PDF (the PDF-redaction family), compressing a PDF (the PDF-compression family), annotating a PDF (the PDF-annotation family), checking whether a container number string is well-formed (the container-number-validation family), checking whether a ship number string is well-formed (the IMO-validation family), checking whether a subscriber identity string is well-formed (the IMSI-validation family), checking whether a tax identifier string is well-formed (the VATIN-validation family), checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family), checking whether a classification string is well-formed (the classification-validation family), checking whether a six-character classification string is well-formed (the CFI-validation family).
