#include <assert.h>
#include <stdio.h>
#include "core_mqtt.h"
#include <stdbool.h>

int main(void) {
    bool matches = false;
    assert(MQTT_MatchTopic("home/kitchen/temp", 17, "home/+/temp", 11, &matches) == MQTTSuccess && matches);
    assert(MQTT_MatchTopic("home/kitchen/temp", 17, "home/#", 6, &matches) == MQTTSuccess && matches);
    assert(MQTT_MatchTopic("home/kitchen/temp", 17, "home/+/humidity", 15, &matches) == MQTTSuccess && !matches);
    assert(MQTT_MatchTopic("office/kitchen/temp", 19, "home/#", 6, &matches) == MQTTSuccess && !matches);
    puts("MQTT filters: 2 matches, 2 nonmatches");
    return 0;
}
