# Interview

## Exploring data with ggvis

**Julie Steele:** Hi, I'm Julie Steele with O'Reilly Media, and I'm here with Hadley Wickham of RStudio. We're hoping to talk a little data viz today. You're very well known for ggplot and ggplot2, and now there's ggvis. What is that?

**Hadley:** Sure. The goal of ggvis is to take ggplot2 on the web and make it interactive and dynamic and do some of this cool stuff that D3 can do, but without having to write a thousand lines of JavaScript code, and to make it part of the workflow of a statistician, of a data analyst, of a data scientist.

**Julie Steele:** Speaking of D3, it seems like there's become this D3, ggplot, and there's Processing, and there's Tableau, but how do you see the different tools and how they're interacting and whether there's a rivalry or—

**Hadley:** I think it's really useful to think about two broad camps of graphics: exploratory graphics, which you're using to gain insight into the data, and then communication graphics, which you're using to help other people understand. The New York Times is a great example of what they do is communication graphics. If you're going to reach 100,000 people with a plot, it's worth spending a week on it.

But if it's just you looking at that plot and you're getting a momentary insight and moving on to the next one, then you don't want to spend more than a few seconds to create it. I think that that's the big tension: do you want something that's really polished and you're willing to spend a lot of time, or do you want something quick and dirty that you can iterate really quickly?

![Julie Steele listens as Hadley Wickham gestures with both hands, seated opposite her against a city skyline.](images/00085.jpg)

Hadley describes the trade-off between polished graphics and quick exploration.

**Julie Steele:** So ggvis aims to be that more polished?

**Hadley:** ggvis and ggplot2 are definitely on the exploratory side. D3 and Tableau are a bit more on the polished communication side, I think.

**Julie Steele:** Because you see people falling into that real team one or the other side.

**Hadley:** Yeah. A lot of it's like, if that's all you do, if all you do is communicate, then you don't realize that there's people using exploration. If all you're doing is exploration, you don't realize about that side.

![The two speakers sit facing each other and gesture with open hands against a cityscape backdrop.](images/00118.jpg)

Discussing exploration and communication.

**Julie Steele:** Yeah. The way you see it, are job functions really so neatly split between exploring and communicating, or should a data visualizer or designer be doing both?

**Hadley:** I guess data scientists definitely have to do both, right? Because you discover it, and it doesn't matter what you find out about the data unless you can communicate it to someone else. You're almost always communicating to decision makers within your organization.

Those plots, you're not reaching hundreds of thousands of people, but you're reaching the three or four most important people in your organization. You want to spend some time. I don't think there are many people who all they do is analyze data and then don't tell anyone about it. But there's definitely people all they do is communicate data and make beautiful web graphics and that kind of stuff.

## Bringing R graphics to the web

**Julie Steele:** We're seeing the web become king here, and everything is eventually funneling into JavaScript. D3.js and Processing.js, and how does ggvis or whatever will become of ggplot2 fit in with that?

**Hadley:** ggvis, there's the R side of it, and then the way it's drawn is a regular HTML page. It's in-browser, it's using HTML, CSS, JavaScript, all that standard stuff.

![A close-up shows the man speaking; no ggvis graphics or code are visible.](images/00199.jpg)

Explaining how ggvis displays graphics.

That's really cool because you can show it to your boss on their iPad, and it's a nice win if you're a data scientist. You can make this stuff that gives you superpowers, it makes you look really good because you're creating these nice web graphics, and it's five lines of R code or 10 lines of R code.

That's sort of against my earlier point where I'm arguing that ggvis is more about exploration, but there's definitely that communication side as well. Your exploratory graphics have to have some degree of polish so you can present them and give a nice artifact to someone who's—

**Julie Steele:** Do you have any ideas about what's next? We've heard people saying for years the web is dead, blah blah blah, but are we shooting for the wrong target by moving everything to JavaScript?

**Hadley:** I don't think so. I think the web, if you're not thinking web, then you should be. The R community is still trying to catch up to the web, let alone think about what's next.

But the whole tool stack, HTML and JavaScript and CSS, it's all still improving so fast, and there's such competition between the browser makers, and JavaScript's getting faster and faster, and people are getting better at writing in the large in JavaScript and writing fast JavaScript code. I think it's a really exciting ecosystem.

## R users beyond statistics

**Julie Steele:** When you talk about the R community, there's some idea out there that that mostly comprises people who've come up through a formal statistics background, but do you see people coming into that community from backgrounds other than statistics or—

![The woman gestures as she speaks, while the man listens from the adjacent chair.](images/00295.jpg)

Discussing backgrounds in the R community.

**Hadley:** Yeah, definitely. R is definitely a quirky programming language, but one thing that's really cool is that people can pick it up without much formal training or any formal training and start creating nice plots and doing little models and exploring their data. People from anywhere you can imagine are starting to use it and play with it.

That's one of the things that I really like about my job, is talking to these people, you have no idea that they're using R. I've talked to a Danish cheese scientist, a shrimp farmer in Morocco, an airport planner, Disneyland uses it for queue management, and there's everything you can imagine.

I think R is a little bit unlike other programming languages because most people using it are not a programmer. They don't often attend programming language conferences. They're not on mailing lists, they're not on Stack Overflow, they're not on Twitter. They're doing their job and using R as part of it.

## Using R alongside other languages

**Julie Steele:** We're starting to see a lot of people picking up multiple tools. You got a question at the end of your session today about IPython notebooks and R support for that. One of the great things about IPython is it lets you use multiple languages and put everything in one place. Are you seeing people getting more interested in using multiple tools together?

**Hadley:** Yeah, I think that I use R for everything, but that's just me, and I recognize in real life people are using Python and R and starting to look at Julia, or they might be using Java. One thing that I thought was really interesting with the O'Reilly Data Science Survey was the one commonality for everyone is SQL. Everyone has a second language, and that language is SQL.

There's no one doing data science in just one language. Going from one to two is a big step, but from two to three is not a big deal. I think it's nice to be able to pick the right tool for the right job, and some people like me will be specialists in R and Python or Julia or JavaScript, but most people are going to have strengths in one probably main language and dabble in others for things that they're particularly well suited for.

**Julie Steele:** If you could have one superpower that you could add to R or add to your toolkit, what would that be?

![A close-up shows the man seated against the cityscape backdrop.](images/00437.jpg)

Considering a superpower for R.

**Hadley:** I think making R super fast. This happened with JavaScript because people spent millions and millions of dollars. If the same thing could happen to R, that would be the icing on the cake. That would be really cool.

**Julie Steele:** Neat. You never know. Thank you for talking with me today.

**Hadley:** It's been a pleasure.
