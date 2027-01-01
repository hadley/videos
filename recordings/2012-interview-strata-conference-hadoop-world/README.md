# Interview

## Power and iteration speed in web visualization

**Mac:** How do web visualization tools compare to traditional visualization tools?

![Slocum, identified as O’Reilly Media’s online managing editor, sits behind a laptop across from the guest.](images/00002.jpg)

Mac Slocum introduces the visualization topic.

**Hadley:** I think one of the big differences right now, and I’m thinking mainly of D3, which is one of the most popular toolkits, is the investment, how much time you need to put in to make a compelling visualization. I think web visualization tools currently, you need to put in hours or days. And that’s only worthwhile if you’re trying to reach thousands or hundreds of thousands of people.

That said, the reason you have to put so much time in is you have an incredible amount of power and flexibility, which is fantastic when you’re trying to tailor something really unique for a given problem. The type of visualization I do, however, most of the time there’s only one person who sees the visualization, that’s me, and I look at it for five seconds and I throw it in the trash.

What I think is missing in web visualization currently is that speedy iteration. It’s really hard to get to the right visualization you want to show people. I think, like many people, when you do web visualization, you spend some time in another traditional visualization tool figuring out what you want to show.

## The future of web data visualization

**Mac:** What should we be watching for in web data visualization?

**Hadley:** I’m betting on web data visualization. The next iteration of ggplot2, which is my plotting package for R, is going to be probably rendered on the web, probably using D3.

I think it’s amazing: the browsers are competing really heavily on performance. They work cross-platform. They make such a nice development environment compared to something like using GDK or Qt. And then they work on the iPad.

I think that’s, in some ways, a killer feature for many people: you do a visualization for work and you can show it to your boss on the iPad, which is awesome. I think there’s lots of interesting things going on. D3 is really great. Kevin Lynagh is working on C2, which is a plotting library based on the grammar of graphics in Clojure that can compile to JavaScript and then for web visualization.

I think there’s a lot of really interesting stuff going on. We’ll see some cool tools in the near future.

## R as a tool for discovery data science

**Mac:** Switching gears a little bit and picking up on tools, what do you feel are the two or three most important data science tools?

![Slocum gestures across the table toward the guest, who listens beside an open laptop.](images/00144.jpg)

Slocum asks about data science tools.

**Hadley:** One thing I’ve noticed at this conference is that there’s many ways to split up data science, but one thing that I think is a useful way of thinking about it is discovery data science versus production data science. First of all, you’ve got to figure out what is it you’re interested in and what’s useful for your company, and then you have to go and roll it out.

My focus is really on discovery. For discovery, I think R is the best tool for the job currently because it provides the three main tools that a data scientist needs: data munging and manipulation, transformation, modeling, and visualization.

R has many flaws, but I think currently there’s so much flexibility, there’s so many add-on packages. Anything that’s coming out of the statistics research, people are publishing R packages, you can get access to the cutting-edge stuff straight away.

## Smoothing the path from discovery to production

**Mac:** Last question for you, and reversing it a little bit, what are the things that data scientists need most but they don’t currently have?

**Hadley:** I think that again, production and discovery currently need fairly different toolchains. It’s not a complete dichotomy. Thinking like R is over here, it’s mostly discovery, you can push it out to some extent into production. Java is all the way over here, fantastic in production, but not so great for discovery.

I think some of the talks I’ve seen here ask: how can we make that continuum smoother? How can we make it easier for people to move from discovery to production? And we’ve seen things like Metamarkets, Druid, and Cloudera, Impala. How do we take these tools like Hadoop, which was very high throughput but also high latency, how do we make them low latency so we can use them for interactive discovery?

I think generally making that continuum smoother, I think it would be wonderful if it was possible for one language to span the whole continuum. My feeling is it’s just not that possible. Again, it comes back to how much time do you want to invest in infrastructure? If you’re doing it just for one person, you don’t want to invest any time. If you’re doing it for 100 million people, you’re willing to invest a lot of time setting up server farms and whatever you need.

**Mac:** Thanks for being with us.

**Hadley:** You’re welcome. Thank you.
