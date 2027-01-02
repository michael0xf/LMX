#include "common.h"
#include "coremqtt/source/include/core_mqtt.h"

int main(void)
{
    bool ok = false;
    CHECK(MQTT_MatchTopic("a/b", 3, "a/+", 3, &ok) == 0);
    printf("%d", ok);
    return 0;
}
