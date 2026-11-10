#!/usr/bin/env python3
"""Rebuild the rendered RF conversation archive and lossless paragraph index.

Reads the preserved local originals, never the ephemeral attachment directory.
The paragraph index groups exact repeats for navigation; it does not adjudicate
claims. Byte checksums ensure the originals are unchanged.
"""
from pathlib import Path
import hashlib
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
TOPIC = ROOT / '07_radio_frequency_skin_tightening'
MANIFEST = TOPIC / 'data/rf_conversation_intake_2026-10-11.json'


def build():
    manifest = json.loads(MANIFEST.read_text())
    blocks = {}
    texts = {}
    for source in manifest['sources']:
        raw = (TOPIC / source['local']).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == source['sha256'], source['id']
        assert len(raw) == source['bytes'], source['id']
        text = raw.decode('utf-8')
        texts[source['id']] = text
        for match in re.finditer(r'\S[^\n]*(?:\n(?!\s*\n)[^\n]*)*', text):
            paragraph = match.group(0)
            if not paragraph.strip():
                continue
            digest = hashlib.sha256(paragraph.encode()).hexdigest()
            item = blocks.setdefault(digest, {'id': digest, 'text': paragraph, 'occurrences': []})
            start = text.count('\n', 0, match.start()) + 1
            item['occurrences'].append({'source': source['id'], 'start_line': start,
                                        'end_line': start + paragraph.count('\n')})

    paragraph_data = {'compiled': manifest['compiled'],
                      'method': 'Exact paragraph grouping; all text retained. No independent-evidence inference.',
                      'unique_paragraphs': len(blocks),
                      'paragraph_occurrences': sum(len(x['occurrences']) for x in blocks.values()),
                      'blocks': list(blocks.values())}
    (TOPIC / 'data/rf_conversation_paragraphs_2026-10-11.json').write_text(
        json.dumps(paragraph_data, ensure_ascii=False, indent=2) + '\n')

    lines = ['# October 11 RF intake: coverage, corrections and complete conversations', '',
             '*Organized October 11, 2026. Five supplied text files, four unique full-text exports. '
             'All five originals are preserved byte for byte; repeated passages do not count as independent evidence.*', '',
             '## Where to read the filtered information', '',
             '| Research lane | Rendered destination | Content preserved |',
             '|---|---|---|',
             '| Models, manuals and RF features | [Model atlas](index.html#doc23) | Every supplied Silk’n H-code/attachment, NEWA family and catalogue SKU; power/revision conflicts; other RF brands and shopping-channel distinctions |',
             '| Geometry, patents and clinical papers | [NEWA versus Silk’n evidence](index.html#doc24) | Phase control/company connection; professional versus home claims; study denominators, endpoints, bias, historical corrections and preventive-goal limits |',
             '| Treatment cadence and energy | [Time and trial protocols](index.html#doc25) | Per-area/session/week/course/maintenance workload; consumer versus trial schedules; unknown energy and thermal dose |',
             '| Listings, prices, purchase preference and owner reports | [Corded buying comparison](index.html#doc26) | Four listing ranks/scores, all price leads and targets, gels, dates, inspection criteria, reviews and user’s recorded plan |',
             '| Complete wording and duplicate history | This archive, below | All supplied text, including repeated answers, stripped citation labels, interface fragments and abandoned interpretations |', '',
             'These pages extend the existing [power atlas](index.html#doc19), '
             '[source register](index.html#doc21) and [clinical map](index.html#doc11). '
             'Verified existing dataset rows are not replaced with unverified imported claims.', '',
             '## Intake inventory', '',
             '| ID | Supplied export | Bytes | Lines | SHA-256 | Duplicate status |',
             '|---|---|---:|---:|---|---|']
    for source in manifest['sources']:
        lines.append(f"| {source['id']} | {source['title']} | {source['bytes']:,} | {source['lines']:,} | "
                     f"{source['sha256']} | {source.get('duplicate_of', 'Unique full-text export')} |")
    lines += ['', 'Checksums in the [intake manifest](data/rf_conversation_intake_2026-10-11.json) '
              'map the retained files to the attachments. The [paragraph index](data/rf_conversation_paragraphs_2026-10-11.json) '
              f'preserves **{len(blocks):,} unique paragraph blocks** with **{paragraph_data["paragraph_occurrences"]:,} '
              'source/line occurrences, including repeats. It is a recovery index, not a claim-verification score.', '',
              'RFI04 and RFI05 have identical bytes and hashes. RFI02–RFI04 also repeat substantial earlier answers. '
              'Both duplicate originals remain in the capture folder; their identical text is displayed once below.', '',
              '## Reconciliation and missing material', '',
              '| Imported statement or artifact | Treatment in this update |',
              '|---|---|',
              '| NEWA preferred, then Silk’n preferred at low price | Preserve the sequence; separate theoretical field-control/evidence confidence from demonstrated efficacy and historical value judgments. |',
              '| Skin cutoff as advantage | Retain approximately 42°C NEWA and 41–43°C Titan control band; these do not measure deep-tissue temperature. |',
              '| H2111/H2112 10 versus 12 W; H2502 15 versus 20 W | Preserve both manual-version claims; exact revision matters. No averaged or automatically transferred rating. |',
              '| sensiLift 10 ±1 W headline | Preserve original wording; model atlas uses the later 9 ±1 W hardware and selectable treatment-output distinction from the existing source register. |',
              '| NEWA four-week trial versus Silk’n ten-week manual | Separate consumer schedules and six-week original HST trial; include corrected weekly workload and unknown energy. |',
              '| Four pictured devices and NEWA listing | Photos were not delivered with these text exports; model/date/condition descriptions remain reported observations. |',
              '| “Confirmed” 2020 date and approximate 2018 date | Preserve the source wording below; synthesis labels them reported and tentative, respectively. No date inferred solely from H-code. |',
              '| Six-page PDF/DOCX saved to Library | Mentioned in conversation, not supplied; the missing file contents/figures cannot be recovered from text alone. |',
              '| Videos, Reddit posts, eBay pages, guides and 2026 review | Stripped source labels mostly lack URLs; retain names and findings as leads without inventing destination links. |',
              '| Geometry sketches and workload charts | Text/captions retained where present; missing original graphical assets are not presented as recovered. |',
              '| Age/sex and preventive goal | Preserved as conversation context; pivotal-label limitations remain distinct from later mixed-sex studies. |',
              '| Corded-only preference | Explicitly governs the current reading shortlist; rechargeable families remain in the historical inventory. |', '',
              '## Sources and preservation status', '',
              '[October 11 verbose source log](source_docs/research_resource_log_2026-10-11.txt) '
              'records incoming files, prior local evidence, external access limitations and the phase-control patent. '
              '[Preserved patent PDF](source_docs/conversation_intake_2026-10-11/US8206381B2_phase_control.pdf). '
              'The intake contains no original image, PDF guide or DOCX guide. No new marketplace availability is claimed.', '',
              '## Complete conversations', '',
              '> **Historical supplied conversations — not an endorsed current guide.** The wording below is unchanged, '
              'including earlier overstatements and later corrections. Read the organized pages above for the reconciled '
              'interpretation. Source-label and interface fragments are retained because the request was to lose no information.', '']
    for source in manifest['sources']:
        if source.get('duplicate_of'):
            continue
        text = texts[source['id']]
        lines += [f"<details class=\"intake-export\"><summary>{html.escape(source['id'] + ' · ' + source['title'])}</summary>", '',
                  f'<pre class="submitted-transcript" data-intake-id="{source["id"]}" '
                  'style="white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;background:transparent;color:inherit;padding:16px 0;">'
                  + '<span aria-hidden="true"></span>' + html.escape(text) + '</pre>', '', '</details>', '']
    lines += ['RFI05 is identical to RFI04 above; both original files and both attachment identities are preserved.', '']
    output = '\n'.join(lines)
    for source in manifest['sources']:
        assert html.escape(texts[source['id']]) in output, source['id']
    (TOPIC / '27_october11_intake_and_complete_conversations.md').write_text(output)
    print(f"ARCHIVE OK: {len(manifest['sources'])} originals, {len(set(x['sha256'] for x in manifest['sources']))} unique exports, "
          f"{len(blocks)} unique paragraphs; every full source text present")


if __name__ == '__main__':
    build()
