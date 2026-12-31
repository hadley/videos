# I sold my family secrets and all I got was $15

Good evening, everyone. My name's Hadley Wickham, as Derek said, and I'm going to tell you about how I sold my family secrets and all I got was $15.

![Wickham stands beside a partially visible title slide. A lower-third identifies him and gives the talk title: “I Sold My Family Secrets and All I Got Was $15.”](images/00006.jpg)

Hadley Wickham introduces his talk.

The story starts with my family secrets, which are a set of recipes from my mother, handed down from her mother, and so on back to the beginning of history. These were all collected in a series of loose-leaf notebooks, and when I was about 15, I began putting them into an Access database, as that was something I was interested in at the time.

![A slide shows an arrow from a recipe notebook to a computer hard drive.](images/00017.jpg)

Family recipes moved from notebooks to a database.

Fast forward a couple of years, become interested in websites, so I built us a recipe website so our far-flung family can access the recipes wherever they are. You can tell it's a Rails website because we've got the obligatory live search box there.

![A slide shows a small screenshot of the site, with an arrow labeling the search box, and the address recipes.had.co.nz.](images/00033.jpg)

The family recipe website includes a live search box.

After that had been up for a couple of months, I thought, let's look at the web statistics. I'd only told my family about it, so I was interested to see how much they were using it. I was really surprised to find out we were getting 400 or 500 hits a day.

![The slide says “Let’s make some money!” beside an illustration of a figure with a dollar sign and flying banknotes.](images/00048.jpg)

A slide announces a plan to make money.

We thought, let's make some money, let's put Google Ads, and here is what we were hoping to earn. You might guess from the title of the talk that we didn't quite get to the stack of dollar bills, but I think we've got some interesting ads coming up. Here's the most interesting one that appears: lose 20 lb in 6 weeks. Hopefully, if you're making a big cake, then you can know how to lose all that weight as well.

![A slide shows two columns of ads. Wickham points toward an ad in the right-hand column, which he discusses as promising weight loss in six weeks.](images/00079.jpg)

Wickham points to an ad on the slide.

![Wickham stands beside the two-column list of ads, including the weight-loss ad he has singled out.](images/00087.jpg)

The ads remain on screen.

## Search engine optimisation

Once we had got these ads up, I had some incentive to improve the website and to try and get more money coming in. The first thing I tried was some basic search engine optimization to increase the number of visitors to the site. I was interested to put into practice some of the things I'd been reading about for a while.

![A slide shows a recipe URL changing from /25 to /25/apricot-cake.](images/00106.jpg)

Adding recipe names to URLs

The first thing I did was change the URL. First of all, it started off with a slash and then the ID number of the recipe, and I added onto that the name of the recipe as well. Hopefully Google would rank those higher as well. Unfortunately, Google didn't notice for a while, so I tried waiting and I tried using sitemaps, but in the end, I had to manually go in and tell Google using HTTP redirects that these are the new URLs for the website.

![A slide shows recipes.had.co.nz/25 changing to recipes.had.co.nz/25/apricot-cake.](images/00112.jpg)

Recipe URLs gain descriptive names.

What difference did that make? Qualitatively, it made a big difference. For pretty much every recipe I tried, it looked like we'd moved up the search rankings a lot.

![Fireworks appear beneath the words “qualitatively: big difference!” and above “But quantitatively?”](images/00138.jpg)

A slide contrasts qualitative and quantitative results.

Quantitatively was a bit of a different story. Going to show you here a plot of my earnings. Here you can see the princely sum of a dollar a day, and this is after Google hit the new URL. You can see a massive increase in our earnings there.

![Earnings fluctuate around or below $1 a day, with no obvious sustained increase after the arrow marking the URL change.](images/00150.jpg)

Daily advertising earnings

## Building community

The next thing I thought I'd try would be building community. Perhaps if I can attract more people, at least I can get the same people coming back again and again. Being pretty lazy, I tried the simplest thing I could think of using this website, JS-Kit. It provides JavaScript comments for your page. All you need to do is add a single line of JavaScript, and it puts quite a nice little comment engine on each of your pages.

![The projected slide shows the JS-Kit website, which the speaker describes as a way to add comments to recipe pages.](images/00180.jpg)

JS-Kit website

![The projected slide shows a JS-Kit webpage with explanatory text and a sidebar.](images/00192.jpg)

JS-Kit offers a way to add comments to the site.

I don't think it's served to build community much, but it certainly provides some humorous examples. Someone tried making Russian fudge and they ruined their gold-handled pot. Pretty sad story there.

![The presenter points to a highlighted comment in a list, while recounting a reader’s mishap making Russian fudge.](images/00199.jpg)

Recipe comments on screen

![The same comments slide remains on screen, with one entry boxed; the text is too small to read clearly.](images/00205.jpg)

Highlighted reader comment

Also, some helpful person decided to go through our vegetarian recipes and make sure they were all vegetarian. We're not really strict vegetarians, so a lot of them had chicken stock. This helpful person anonymously told us that they weren't all vegetarian. Thanks, anonymous commenter.

![A projected comment addresses someone who had pointed out chicken stock in several recipes.](images/00219.jpg)

A commenter responds to criticism of chicken stock in vegetarian recipes.

## Regional differences?

One last thing I wanted to investigate: it's a .co.nz domain name, and I was interested in, is that going to make the site rank higher when we search through google.co.nz? I'm going to start off with a fairly generic search. If we look at banana cake on google.com, you can see my recipes website doesn't appear anywhere on the front page, and you've got to go through about the fifth page before you find a banana cake recipe.

![A projected Google.com results page shows a list of search results; the individual entries are too small to read.](images/00249.jpg)

A banana cake search on Google.com.

However, when you search on google.co.nz, we're up here at number four. These regional search engines, these regional Google varieties really do make a huge difference in your ranking. I think in this case, it's pretty appropriate because most of these recipes are New Zealand recipes.

![A Google results page labeled google.co.nz is projected. The speaker says the recipe site ranks fourth, though the individual listings are too small to read.](images/00262.jpg)

Google New Zealand search results

In conclusion, I sold my priceless family secrets and all I got was $15. I'm hoping that all of you can visit the recipe website now and perhaps generate some more income for me.

![A slide says, “I sold my priceless family secrets and all I got was $15,” and displays recipes.had.co.nz.](images/00271.jpg)

The speaker sums up the recipe site's earnings.

I'd like to conclude with this quote from Woodrow Wilson on the difficulties of making a short talk. It's been really fun preparing for this, but it really has been a lot of work. Thank you.

![The slide quotes Wilson as saying that a ten-minute speech requires a week of preparation, while he is ready to speak for an hour immediately. The speaker stands beside the screen.](images/00299.jpg)

A Woodrow Wilson quote on preparing a short talk.
