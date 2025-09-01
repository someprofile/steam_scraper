import requests
import lxml.html


#the requests package is used to interact with web pages. 
#In this case it sends a GET request to the designated url and returns a Response object or requests.Response. 
#
#What is happening here? 
#we are passing in the url from steams "new" page into the .get() method from the requests package
#that returns with a Response object (containing the server's response to an HTTP request) which will be labeled as a variable named steam_response
steam_response = requests.get('https://store.steampowered.com/explore/new/')

#XML is a markup language using tags like HTML. Unlike HTML, it has no predefined tag types.
#XML was built to store and transport data, while HTML was built around how to display and arrange data.
#the lxml package allows python to interact with XML data, which can work between different softwares and languages
# 
# going forward with the assumption that the Response object named html contains the HTML code of the website as a string
#
# the .content() method returns the content of the response object quote "in bytes"
# the .fromstring() method takes a string object containing XML data and returns an Element instance containing all that XML 
# the lxml.html.fromstring() is meant for HTML, takes a string as input and returns an HTMLElement, an object representing the tree structure of an HTML document
# so html.content returns a string of the response object html, and the lxml.html.fromstring() method takes that and returns an HTMLElement to be labeled as a variable named doc
doc = lxml.html.fromstring(steam_response.content)

#takes the HTMLElement doc and searches through it to find all elements (the // says to search the entire tree and sub trees and not just one layer deep) that have a div tag, an id attribute, and a named id of "tab_newreleases_content"
#this is returned as a list, but only the first element of the list is selected
#this one div is selected for because it contains all the information on popular new releases in the tabs and XML data within it
#this div is put under the variable new_releases
new_releases = doc.xpath('//div[@id="tab_newreleases_content"]')[0]

#we now need to extract data from within the new_releases div/tag using xpath again
# the . says we will only be looking inside this listed tag
# the // along with the . mean we will look in all sub tags, but only inside new_releases
# div means we will be seaching for div tags
# the @ means we will be looking for a modifier to the div tag, in this case the class modifier
# we will be searching for all div classes named tab_item_name
# the /text() means we will return the text contained within the div
# the text in all the matching divs will be added to a list that will be returned and named the variable titles
titles = new_releases.xpath('.//div[@class="tab_item_name"]/text()')

#using the same methods as before, we obtain the prices of these games
prices = new_releases.xpath('.//div[@class="discount_final_price" or @class="discount_final_price free"]/text()')

#we now create a list of genre tags attached to each game
#we first create a list named tag_divs of all the HTMLElements of each genre tag, they are <span> tags in this case
#then we loop through the list of elements, extract the text using the .text_content() method (which returns the text content of the element, including the text content of its children, with no markup.)
#and the text of the genre tags is added to a new list named tags
tags_divs = new_releases.xpath('.//div[@class="tab_item_top_tags"]')
tags = []
for div in tags_divs:
    tags.append(div.text_content())

#we then separate the list into a list of lists so each genre tag is a separate element
tags = [tag.split(",") for tag in tags]




#now we are extracting the platforms the games are played on
#first we extract the "tab_item_details" div and put it under platforms_div, all platform info is under there
#then we make an empty list total_platforms to hold our results 
#within the for loop
#   we extract a span tag if it contains a class modifier and "platform_img"
#   we create a new list called "platforms" and
#   we select the "class" element of temp, split it into a list separated by a space " " (since each platform is named "platform_img win" and such), 
#   and select the last element in said list to add to the "platforms" list (doing this for each element in the temp list)
#   we then remove all elements with "group_separator" in the "platforms" list as this is just a separator between VR and not
#   we then add the list "platforms" to "total_platforms" to create a list of lists.
platforms_div = new_releases.xpath('.//div[@class="tab_item_details"]')
total_platforms = []

for game in platforms_div:
    temp = game.xpath('.//span[contains(@class, "platform_img")]')
    platforms = [t.get('class').split(' ')[-1] for t in temp]
    if 'group_separator' in platforms:
        platforms.remove('group_separator')
    total_platforms.append(platforms)



#using the zip function, we tale all the lists we've made and attach them together in a dictionary for each game, and add each dictionary to a list

output = []
for info in zip(titles,prices, tags, total_platforms):
    resp = {}
    resp['title'] = info[0]
    resp['price'] = info[1]
    resp['tags'] = info[2]
    resp['platforms'] = info[3]
    output.append(resp)


#print(total_platforms)
#print(tags[33])
#print(total_platforms[33])


for thing in output:
    print(thing)



#print(titles, prices)
#print(tags)