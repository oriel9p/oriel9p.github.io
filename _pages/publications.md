---
layout: archive
title: "Publications"
permalink: /publications/
author_profile: true
---

{% if site.author.googlescholar %}
  <div class="wordwrap">Full and up-to-date list on <a href="{{site.author.googlescholar}}">Google Scholar</a>.</div>
{% endif %}

{% include base_path %}

{% assign pubs = site.publications | sort: "date" | reverse %}
{% assign current_year = "" %}
{% for post in pubs %}
  {% assign pub_year = post.date | date: "%Y" %}
  {% if pub_year != current_year %}
    <h2 class="pub-year">{{ pub_year }}</h2>
    {% assign current_year = pub_year %}
  {% endif %}
  {% include archive-single.html %}
{% endfor %}
