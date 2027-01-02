"""Generate Win32 i686 import bindings for optional OS facilities."""
# The number of four-byte argument slots comes from the stdcall decoration.
# These APIs all use integer/pointer arguments and a return value of at most
# one word. Return only error indications if an optional facility is absent.
APIS = {
    "dnsapi": {"DnsQuery_UTF8": (6, 9004), "DnsFree": (2, 0)},
    "iphlpapi": {"GetAdaptersAddresses": (5, 50)},
    "crypt32": {"CertOpenStore": (5, 0), "CertCloseStore": (2, 0),
                "CertEnumCertificatesInStore": (2, 0)},
    "secur32": {"AcquireCredentialsHandleA": (9, 0x80090302),
                "InitializeSecurityContextA": (12, 0x80090302),
                "FreeContextBuffer": (1, 0x80090302), "DeleteSecurityContext": (1, 0x80090302),
                "FreeCredentialsHandle": (1, 0x80090302)},
    "setupapi": {"CM_Get_Device_IDA": (4, 19), "CM_Get_Parent": (3, 19),
                 "CM_Locate_DevNodeA": (3, 19), "SetupDiDestroyDeviceInfoList": (1, 0),
                 "SetupDiEnumDeviceInfo": (3, 0), "SetupDiGetClassDevsA": (4, -1),
                 "SetupDiGetDeviceInstanceIdA": (5, 0), "SetupDiGetDeviceRegistryPropertyW": (7, 0)},
    "kernel32": {"GetThreadId": (1, 0), "GetLogicalProcessorInformation": (2, 0),
                 "AddVectoredExceptionHandler": (2, 0), "RemoveVectoredExceptionHandler": (1, 0),
                 "RegisterWaitForSingleObject": (6, 0), "UnregisterWait": (1, 0),
                 "UnregisterWaitEx": (2, 0), "AttachConsole": (1, 0),
                 "CreateHardLinkW": (3, 0), "SetThreadExecutionState": (1, 0)},
    "gdi32": {"GetICMProfileW": (3, 0)},
    "user32": {"EnumDisplayDevicesW": (4, 0), "GetClipboardSequenceNumber": (0, 0),
               "RegisterDeviceNotificationW": (3, 0), "UnregisterDeviceNotification": (1, 0),
               "RegisterRawInputDevices": (3, 0), "GetRawInputBuffer": (3, -1),
               "GetRawInputData": (5, -1), "GetRawInputDeviceInfoA": (4, -1),
               "GetRawInputDeviceList": (3, -1), "FlashWindowEx": (1, 0),
               "SetLayeredWindowAttributes": (4, 0), "TrackMouseEvent": (1, 0)}
}


def generate():
    result = []
    for dll, entries in APIS.items():
        for name, (count, error) in entries.items():
            formals = ','.join(f'DWORD p{i}' for i in range(count)) or 'void'
            values = ','.join(f'p{i}' for i in range(count))
            backup = f'if(!f)f=system_entry("security.dll","{name}");' if dll == 'secur32' else ''
            result.append(f"""
DWORD WINAPI nt_{name}({formals}) __asm__("_{name}@{count*4}");
DWORD WINAPI nt_{name}({formals}) {{
    typedef DWORD (WINAPI *func)({formals});
    FARPROC f=system_entry("{dll}.dll","{name}");
    {backup}
    if(f)return ((func)f)({values});
    SetLastError(ERROR_CALL_NOT_IMPLEMENTED);
    return (DWORD){error};
}}
IAT({name},"@{count*4}",nt_{name});
""")
    return ''.join(result)
