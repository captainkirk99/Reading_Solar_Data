---
name: amazon-kdp-back-cover-keywords
description: Write Amazon KDP back-cover copy and backend keywords for a non-fiction book
triggers:
  - user
  - model
---

# Amazon KDP Back-Cover Copy and Backend Keywords

## Purpose

Help authors prepare the marketing metadata for a non-fiction book published through Amazon Kindle Direct Publishing (KDP). This skill produces:

1. Compelling back-cover/description (blurb) copy for the Amazon book detail page.
2. A set of optimized backend keywords for KDP.

The output is tailored to the book *Earth Observation in Practice: A Mission-by-Mission Guide to Reading Satellite Data with NetCDF and Python*, but the method works for any non-fiction title.

## When to Use

Use this skill when you need to:

- Draft or revise the book description for an Amazon KDP paperback or Kindle eBook.
- Select and format the 7 backend keyword slots allowed by KDP.
- Make the listing more discoverable and appealing to the target audience.
- Align cover copy with the actual contents and chapter-level benefits of the book.

## KDP Constraints to Remember

| Field | Limit | Notes |
|-------|-------|-------|
| Book description (back-cover / detail page) | 4,000 characters recommended; shorter is usually better | Can include basic HTML (`<b>`, `<i>`, `<br>`, `<p>`) but plain text is safest. |
| Backend keywords | 7 slots, ~50 characters each | No need to repeat words already in the title/subtitle or in other slots. |
| Title / subtitle | Already set | Do not repeat the full title verbatim in keywords. |
| Categories | Choose from KDP browse categories | Keywords should support, not replace, category selection. |

## What I Need From You

To get the best output, provide any of the following you already have:

1. **Book title and subtitle** — `Earth Observation in Practice: A Mission-by-Mission Guide to Reading Satellite Data with NetCDF and Python`
2. **Target audience** — e.g., data scientists, GIS analysts, Earth-science students, remote-sensing beginners, environmental researchers, educators, space-tech enthusiasts.
3. **Core promise / transformation** — What will the reader be able to do after reading?
4. **Key topics covered** — missions, instruments, data formats, processing pipelines, tools, use cases.
5. **Tone** — academic, practical, tutorial-style, inspiring, business-focused, etc.
6. **Competing or comparable books** — titles the reader might also consider.
7. **Author credentials** — only include if they strengthen trust.

If you do not supply some of these, I will infer reasonable defaults for the Earth-observation niche.

## Back-Cover Copy Formula

A strong KDP description follows this structure:

1. **Hook (1-2 sentences)** — Open with the reader’s pain, curiosity, or ambition. Use the second person.
2. **Problem / Opportunity** — Describe the gap: why existing resources are too hard, too scattered, or too theoretical.
3. **Solution / Book Promise** — State what this book delivers and how it is different.
4. **What’s Inside** — 3-5 concrete takeaways or sections, framed as benefits.
5. **Social Proof or Authority (optional)** — Mention credentials, endorsements, or real-world impact.
6. **Call to Action** — Invite the reader to buy, browse, or start now.

Keep the description scannable: short paragraphs, bullet points if helpful, and benefit-led language.

## Backend Keyword Strategy

Amazon indexes backend keywords for search, but each slot is short. Strategy:

- **Use long-tail phrases**, not single words. e.g. `how to download Landsat satellite imagery` beats `satellite`.
- **Do not repeat** title/subtitle words or words from other keyword slots.
- **Think like the reader**: what would they type into Amazon search?
- **Mix categories**: subject terms, format terms, tool/ecosystem terms, use-case terms, audience terms.
- **Avoid competitor names, misleading claims, or adult content** — KDP can suppress listings for policy violations.
- **Prefer US spelling** for the largest marketplace unless the edition is UK-specific.

## Output Format

I will return:

```text
# Back-Cover / Amazon Description

<plain-text blurb>

# Backend Keywords

1. <slot 1>
2. <slot 2>
...
7. <slot 7>

# Rationale

Brief notes on why the wording and keywords were chosen, plus any alternatives to consider.
```

## Example for This Book

### Back-Cover / Amazon Description

> Satellites are photographing Earth every day, generating vast archives of free data that can reveal forests, floods, cities, crops, and climate shifts in near real time. Yet most researchers, developers, and curious readers never tap that power because the data feels locked behind complex portals, unfamiliar formats, and scientific jargon.
>
> *Earth Observation in Practice* closes that gap. This practical guide shows you how to find, download, and use data from major Earth observation missions — Landsat, Sentinel, MODIS, SWOT, and more — without needing a PhD in remote sensing.
>
> Inside, you’ll learn how to:
> - Navigate open data portals and pick the right mission for your question.
> - Handle common file formats such as HDF, NetCDF, GeoTIFF, and cloud-optimized formats.
> - Build repeatable workflows for land, ocean, atmosphere, and cryosphere analysis.
> - Turn raw satellite data into maps, insights, and decisions.
>
> Whether you’re a data scientist expanding into geospatial work, an Earth-science student, an environmental analyst, or a developer building location-aware applications, this book gives you a clear, hands-on path from first download to finished analysis.
>
> Start exploring Earth from space today.

### Backend Keywords

1. `earth observation data tutorial beginners`
2. `satellite remote sensing Python workflows`
3. `Landsat Sentinel MODIS SWOT data download`
4. `geospatial data analysis NetCDF GeoTIFF`
5. `environmental monitoring satellite imagery`
6. `open NASA ESA Earthdata Copernicus`
7. `climate change GIS data scientists`

## How to Use This Skill

Tell me:

- “Write back-cover copy and keywords for *Earth Observation in Practice*.”
- “Make the tone more technical / more beginner-friendly.”
- “Suggest alternative keywords focused on [audience or topic].”
- “Shorten the description to under 1,500 characters.”
