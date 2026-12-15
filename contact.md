---
title: Contact
permalink: /contact/
---
Écrivez-moi à [{{ site.email }}](mailto:{{ site.email }}).

{% for r in site.reseaux %}- [{{ r[0] }}]({{ r[1] }})
{% endfor %}
