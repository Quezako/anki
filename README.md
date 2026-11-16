# Anki Web Mirror

Web mirror of my Anki deck. Full card for a kanji or word, with rich template, audio, sentences and mnemonics.

This project renders a browser-based version of a custom Anki vocabulary/kanji card deck. It is designed to display a full card with reading details, full definitions, mnemonics, example sentences, audio hooks, and rich HTML formatting for both kanji and vocabulary entries.

Example:

- https://quezako.com/japanese/anki/anki.php?kanji=%E6%97%A5
- https://quezako.com/japanese/anki/anki.php?key=日

---

## Features

- Full card view for a kanji or vocabulary item
- Rich card template with front/back layout
- Kana and kanji hints
- Mnemonic sections for reading and kanji composition
- Sentence examples with Japanese and translation text
- Audio/media integration hooks
- Flexible lookup by `kanji` or `key`
- Supports MySQL in production and SQLite locally as a fallback
- Built to mirror data from a custom Anki study database

---

## Tech stack

This repository is a lightweight web application built with:

- PHP 7+ for rendering the card HTML and database queries
- MySQL for production data access
- SQLite fallback for local/offline use
- JavaScript + jQuery for the browser-side enhancements
- HTML/CSS for the card templates and styling
- Custom Anki-like card templates stored in `front.tpl` and `back.tpl`
- CSS file: `anki.css`
- JS loader: `anki-loader.js`

---

## Project structure

```text
anki/
├── anki.php              # Main lookup/rendering endpoint
├── anki-loader.js        # Browser-side loader logic
├── anki.css              # Card styling
├── front.tpl             # Front template for card structure
├── back.tpl              # Back template for card structure
├── vocabulary.php        # Vocabulary-related page entry
├── chmn.php              # Chinese variant page
├── dict.html             # Dictionary interface
├── dict.js               # Dictionary client logic
├── assets/               # Shared assets and static content
├── filtered-deck-addon/  # Related deck addon code
├── sentence-rewrite/     # Sentence processing utilities
├── smart-srs/            # SRS-related logic
├── 104518886/            # Stored deck/media data or generated content
└── .gitignore
```

---

## How it works

The application loads a card entry based on a query parameter:

- `?kanji=日` to query a kanji key
- `?key=日` to query a word or item key

The script resolves the data from the database and injects values into the HTML template. The HTML is then transformed to support:

- furigana rendering
- Ruby text for Japanese readings
- conditional blocks based on field availability
- note sections, mnemonics, and example sentence display

When the database is available through MySQL, the app uses that connection. If not, it falls back to the local SQLite database at:

```text
../assets/db/vocab.sqlite
```

---

## Local usage

### Prerequisites

- PHP installed and available on the command line
- A web server capable of serving PHP files, or PHP's built-in web server

### Quick start

From the project root, you can run a local PHP server:

```bash
cd /path/to/10-japanese
php -S localhost:8000
```

Then open:

```text
http://localhost:8000/anki/anki.php?kanji=%E6%97%A5
```

or:

```text
http://localhost:8000/anki/anki.php?key=%E6%97%A5
```

### Production setup

The project expects either:

- a MySQL database named `quezako` with the configured credentials, or
- a SQLite database in `../assets/db/vocab.sqlite`

The database table currently used in the code is named:

```sql
quezako
```

and the lookup is based on fields like:

- `kanji_only`
- `key`
- `Tags`
- `mean`
- `voc_sentence_ja`
- `voc_sentence_fr`
- `voc_notes_personal`
- `kanji_mnemo_personal`
- `read_mnemo_personal`

---

## Example URL

Public example:

```text
https://quezako.com/japanese/anki/anki.php?kanji=%E6%97%A5
```

This renders a card for the kanji 日 with the associated metadata, readings, mnemonics, and sentence fields.

---

## Notes

This repository is not a standard Anki add-on package; it is a web presentation layer for a custom study deck. It is built to present the same information in a browser in a richer, more readable format than a classic Anki card preview.

The project is particularly useful for:

- reading practice
- kanji learning
- vocabulary deck review
- custom mnemonic-rich card display
- self-hosted deck browsing

---

## License

This project is for personal study and deck mirroring. Please check the parent repository or site-specific licensing before reusing it in another publication or commercial environment.
