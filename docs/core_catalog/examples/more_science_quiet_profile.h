#ifndef MORE_SCIENCE_QUIET_PROFILE_H
#define MORE_SCIENCE_QUIET_PROFILE_H

/* Audible modem settings shared by the C99 and LMX examples. */
static const char more_science_quiet_profile[] =
    "{\n"
    "  \"audible\": {\n"
    "    \"checksum_scheme\": \"crc32\",\n"
    "    \"inner_fec_scheme\": \"v27\",\n"
    "    \"outer_fec_scheme\": \"none\",\n"
    "    \"mod_scheme\": \"gmsk\",\n"
    "    \"frame_length\": 25,\n"
    "    \"modulation\": {\n"
    "      \"center_frequency\": 4200,\n"
    "      \"gain\": 0.15\n"
    "    },\n"
    "    \"interpolation\": {\n"
    "      \"shape\": \"kaiser\",\n"
    "      \"samples_per_symbol\": 10,\n"
    "      \"symbol_delay\": 4,\n"
    "      \"excess_bandwidth\": 0.35\n"
    "    },\n"
    "    \"encoder_filters\": {\n"
    "      \"dc_filter_alpha\": 0.01\n"
    "    },\n"
    "    \"resampler\": {\n"
    "      \"delay\": 13,\n"
    "      \"bandwidth\": 0.45,\n"
    "      \"attenuation\": 60,\n"
    "      \"filter_bank_size\": 64\n"
    "    }\n"
    "  }\n"
    "}\n";

#endif
