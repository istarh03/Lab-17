"""
Program Name: rust_repos_visual.py (Lab17_istarh03-2.py)
Author: Istar Hagi
Purpose: Uses the GitHub API to find the most-starred Rust projects and
         plots them as an interactive Plotly bar chart. The chart is saved
         to rust_repos.html. Includes the optional challenge: custom color
         scale, project descriptions in the hover text, and a descriptive title.
Starter Code: Based on python_repos_visual.py from Chapter 17 of
         "Python Crash Course" (Eric Matthes),
         modified to query a different language.
Date: December 17, 2026
"""

import requests
import plotly.express as px

LANGUAGE = "rust"

# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += f"?q=language:{LANGUAGE}+sort:stars+stars:>10000"
headers = {"Accept": "application/vnd.github.v3+json"}

r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

if r.status_code != 200:
    raise SystemExit("GitHub API request failed. Wait a minute and try again.")

# Process repository information.
response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")
repo_dicts = response_dict["items"]

repo_links, stars, hover_texts = [], [], []
for repo_dict in repo_dicts:
    # Turn repo names into active links.
    repo_name = repo_dict["name"]
    repo_url = repo_dict["html_url"]
    repo_links.append(f"<a href='{repo_url}'>{repo_name}</a>")

    stars.append(repo_dict["stargazers_count"])

    # Build hover text: owner and description (description can be None).
    owner = repo_dict["owner"]["login"]
    description = repo_dict["description"] or "No description provided."
    hover_texts.append(f"{owner}<br />{description}")

# Make the visualization.
title = f"Most-Starred {LANGUAGE.capitalize()} Projects on GitHub"
labels = {"x": "Repository", "y": "Stars", "color": "Stars"}
fig = px.bar(
    x=repo_links,
    y=stars,
    title=title,
    labels=labels,
    hover_name=hover_texts,
    color=stars,
    color_continuous_scale="Viridis",
    width=1100,
    height=600,
)

fig.update_layout(
    title_font_size=28,
    xaxis_title="Repository",
    yaxis_title="Stars",
    xaxis_title_font_size=20,
    yaxis_title_font_size=20,
)
fig.update_traces(marker_opacity=0.8)

# Save the interactive chart as an HTML file.
fig.write_html(f"{LANGUAGE}_repos.html")
print(f"Saved chart to {LANGUAGE}_repos.html")