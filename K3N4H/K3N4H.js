const { Client, GatewayIntentBits, EmbedBuilder } = require('discord.js');
const axios = require('axios');
const fs = require('fs');
const client = new Client({ 
    intents: [
        GatewayIntentBits.Guilds, 
        GatewayIntentBits.GuildMembers, 
        GatewayIntentBits.GuildPresences,
        GatewayIntentBits.GuildMessages, 
        GatewayIntentBits.MessageContent
    ] 
});

const token = '';
// Twitch
const twitchClientId = '';
const twitchUserId = '';
const twitchAccessToken = '';
const viewersRoleId = ''; // Replace with the actual role ID
// Youtube
const youtubeApiKey = ''; // Replace with your YouTube API key
const youtubeChannelId = ''; // Replace with your YouTube channel ID
const youtubeRolePing = '' ; // Replace with the actual role ID

let lastVideoId = null;
let lastStreamId = null;

// Load the last video ID from a file
if (fs.existsSync('lastVideoId.txt')) {
    lastVideoId = fs.readFileSync('lastVideoId.txt', 'utf8');
}

client.on('ready', async () => {
    console.log(`Logged in as ${client.user.tag}!`);
    
    // Set the bot's presence
    try {
        client.user.setPresence({
            activities: [{ name: 'Managing the server', type: 1 }],
            status: 'online'
        });
        console.log('Presence set successfully');
    } catch (error) {
        console.error('Error setting presence:', error);
    }

    checkTwitchStream();
    setInterval(checkTwitchStream, 60000); // Check every 60 seconds
    checkYoutubeVideo();
    setInterval(checkYoutubeVideo, 60000); // Check every 60 seconds
});

client.on('guildMemberAdd', member => {
    console.log(`New member joined: ${member.user.tag}`);
    const embed = new EmbedBuilder()
        .setTitle('New Member Joined')
        .setDescription(`Welcome to the server, ${member.user.username}!`)
        .setThumbnail(member.user.displayAvatarURL())
        .addFields(
            { name: 'Username', value: member.user.tag, inline: true },
            { name: 'ID', value: member.user.id, inline: true }
        )
        .setColor('#800080') // Purple color
        .setTimestamp();

    const channel = member.guild.channels.cache.find(ch => ch.name === 'welcome');
    if (channel) {
        channel.send({ embeds: [embed] }).catch(console.error);
    } else {
        console.error('Welcome channel not found');
    }
});

// function logRelevantInfo(message, data) {
//     console.log(message);
//     if (data && data.data) {
//         console.log('Response data:', data.data);
//     }
// }

async function checkTwitchStream() {
    try {
        const response = await axios.get(`https://api.twitch.tv/helix/streams?user_id=${twitchUserId}`, {
            headers: {
                'Client-ID': twitchClientId,
                'Authorization': `Bearer ${twitchAccessToken}`
            }
        });

        if (response.data.data.length > 0) {
            const stream = response.data.data[0];
            if (stream.id !== lastStreamId) {
                lastStreamId = stream.id;
                console.log(`Stream found: ${stream.user_name} is live with title "${stream.title}"`);
                const embed = new EmbedBuilder()
                    .setTitle('Twitch Stream Started')
                    .setDescription(`${stream.user_name} is now live on Twitch!`)
                    .setURL(`https://www.twitch.tv/${stream.user_name}`)
                    .addFields(
                        { name: 'Title', value: stream.title, inline: true },
                        { name: 'Viewers', value: stream.viewer_count.toString(), inline: true }
                    )
                    .setImage(stream.thumbnail_url.replace('{width}', '320').replace('{height}', '180'))
                    .setColor('#800080') // Purple color
                    .setTimestamp();

                const channel = client.channels.cache.find(ch => ch.name === 'twitch');
                if (channel) {
                    channel.send({
                        content: `Hey guys, Kenah is streaming on Twitch ! <@&${viewersRoleId}>`, // Mention the role
                        embeds: [embed]
                    });
                } else {
                    console.error('Twitch live channel not found');
                }
            } else {
                console.log('Stream is already live.');
            }
        } else {
            console.log('No live stream found.');
            lastStreamId = null;
        }
    } catch (error) {
        console.error('Error checking Twitch stream:', error);
    }
}

async function checkYoutubeVideo() {
    try {
        console.log('Checking for new YouTube videos...');
        const response = await axios.get(`https://www.googleapis.com/youtube/v3/search`, {
            params: {
                part: 'snippet',
                channelId: youtubeChannelId,
                order: 'date',
                maxResults: 1,
                type: 'video', // Filter for videos only
                key: youtubeApiKey
            }
        });

        // logRelevantInfo('YouTube API response:', response);

        if (response.data.items.length > 0) {
            const video = response.data.items[0];
            if (video.id.videoId !== lastVideoId) {
                lastVideoId = video.id.videoId;
                fs.writeFileSync('lastVideoId.txt', lastVideoId); // Save the last video ID to a file
                console.log(`New video found: ${video.snippet.title}`);
                const embed = new EmbedBuilder()
                    .setTitle('New YouTube Video')
                    .setDescription(video.snippet.title)
                    .setURL(`https://www.youtube.com/watch?v=${video.id.videoId}`)
                    .setImage(video.snippet.thumbnails.high.url)
                    .setColor('#FF0000') // Red color for YouTube
                    .setTimestamp();

                const channel = client.channels.cache.find(ch => ch.name === 'youtube');
                if (channel) {
                    console.log('Sending message to YouTube channel...');
                    channel.send({
                        content: `Hey guys, a new video has been uploaded on YouTube! <@&${viewersRoleId}>`, // Mention the role
                        embeds: [embed]
                    })
                } else {
                    console.error('YouTube channel not found');
                }
            } else {
                console.log('No new video found.');
            }
        } else {
            console.log('No videos found.');
        }
    } catch (error) {
        console.error('Error checking YouTube video:');
    }
}

client.login(token);
