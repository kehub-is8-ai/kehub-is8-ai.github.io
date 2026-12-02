# KE Hub IS-8 AI community website

## Public hosting

Proposed setup, subject to name availability: create the GitHub Free organisation `kehub-is8-ai` under Andrew’s existing GitHub account, with Andrew as organisation owner. Create its public organisation-site repository `kehub-is8-ai.github.io`. If a different organisation name is chosen, substitute that name in both places. The news editor needs write access to this repository. Copy this project's build.py, artwork.py, public/, news/, settings.json and .github/workflows/pages.yml into the repository on main. In Settings → Pages choose **GitHub Actions**. Under Actions → Publish community website, select **Run workflow**. The successful run links to the website. Later commits to main publish automatically. The build uses Python's standard library.

## Publish news from a browser

A repository owner can invite the designated editor with write access. Once GitHub Pages is enabled, the editor can publish without installing software.

1. Open the repository's **news** folder in GitHub and select **Add file → Create new file**.
2. Name the file with its publication date and a short title, for example `2027-01-12-discussion-report.md`.
3. Write a heading beginning with `# `, followed by a blank line and one or more plain-text paragraphs. Separate paragraphs with blank lines. The existing news item is a template. Only the heading and paragraph syntax are supported.
4. Select **Commit changes**. Commit to main to publish, or choose a new branch and open a pull request for review. Merging publishes the post. The latest dated post appears on the home page and all posts appear on News.
5. Check the Pages workflow and open the live News page. Correct a post using GitHub's pencil icon. Removing a news file and publishing removes the item.

An update to the website does not send an email. An authorised list editor can send the published link to subscribers as a separate announcement.

## Mailing list

The website currently links to the national KE Hub consent form at https://www.kehubmaths.org.uk/newsfeed-sign-up-consent/. This gives immediate access to the Hub-wide newsfeed.

For the dedicated AI list, sign in at https://www.jiscmail.ac.uk/groups/startagroup/ and request an announcement list. The primary owner must use their email address at a qualifying institution. JiscMail expects at least 25% of subscribers to come from the UK education, research or related organisations specified on its form. Suggested request details:

- Proposed name: KEHUB-IS8-AI (subject to availability)
- Title: KE Hub IS-8 AI Community announcements
- Purpose: Share UK mathematical sciences and AI knowledge exchange events, funding calls and project opportunities with researchers and partners in business, industry and government.
- Subscription: Open to interested academic and non-academic partners, with confirmation by email.
- Posting: Named owners or editors only.
- Ownership: Nominate the academic owner and a colleague who can cover list administration. Supply their agreed details when applying.

Once approved, enter the provider-issued HTTPS sign-up link as the value of `community_list_url` in settings.json. The new sign-up option appears ahead of the national list. Test the provider's opt-in and unsubscribe flow with an address you control.

## Events and local preview

The EVENTS entries in build.py supply the dates and summaries on the home and events pages. Keep planning labels until dates and registration have been confirmed. Content is based on the November 2026 community team kick-off deck and the public references linked on the site.

Run `python3 build.py` then open dist/index.html or run `python3 -m http.server --directory dist`. GitHub Pages runs this same build on publication. To publish the private review copy separately, use its original Sites project.

