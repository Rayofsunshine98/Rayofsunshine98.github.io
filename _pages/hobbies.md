---
permalink: /hobbies/
title: "Hobbies"
---

{% for hobby in site.data.hobbies %}
## {{ hobby.title }}

{{ hobby.text }}

{% include photo-grid.html photos=hobby.photos folder="hobbies" %}
{% endfor %}
