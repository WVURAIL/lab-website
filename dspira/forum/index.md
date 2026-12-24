---
layout: page
title: Help
permalink: /forum/
redirect_from: [/forum/antennas/, /forum/astronomy/, /forum/dsp/, /forum/electronics/, /forum/gnuradio/]
lead: Email the lab, or ask in the forum on GitHub Discussions.
meta_description: "Get help with DSPIRA. Email the lab, or ask questions and share radio astronomy projects in the forum on GitHub Discussions."
---
{%- comment -%}
The rooms come from _data/forum.yml. The university's web office allows no forum
on its domain, so this page has no comment box: it sends people to the
Discussions categories on GitHub, where the conversations are kept. Links to
GitHub say so in their text and open in the same tab.
{%- endcomment -%}
{%- assign discussions = "https://github.com/" | append: site.data.forum.repo | append: "/discussions" %}

Email [rail@wvu.edu](mailto:rail@wvu.edu) if you do not use GitHub. Name your lesson, your equipment and your software versions.
Anyone can read the forum. To post, you need a free GitHub account.

Pick the room closest to your question, or browse everything from the button below
the rooms. You can also browse the [earlier conversations](#earlier-conversations).

## The rooms

<ul class="list-unstyled ps-0 row g-4 mb-5">
{%- for pair in site.data.forum.rooms %}
{%- assign room = pair[1] %}
   <li class="col-24 col-md-12 d-flex mb-0">
      <div class="card h-100 w-100 border-0 bg-wvu-not-quite-white">
         <div class="card-body p-4">
            <h3 class="card-title h5 helvetica-neue-bold mb-2">
               <a class="text-wvu-blue" href="{{ discussions }}/categories/{{ room.slug }}">{{ room.category }} discussions on GitHub</a>
            </h3>
            <p class="card-text mb-0">{{ room.blurb }}</p>
         </div>
      </div>
   </li>
{%- endfor %}
</ul>

<p class="mb-5">
   <a class="btn btn-wvu-blue" href="{{ discussions }}">Open the DSPIRA forum on GitHub</a>
</p>

## Earlier conversations {#earlier-conversations}

These links open the original threads on GitHub. Use the rooms above to start a new discussion.

<ul>
{% for thread in site.data.earlier_discussions %}
  <li><a href="{{ thread.url | escape }}">{{ thread.title | escape }}</a></li>
{% endfor %}
</ul>
