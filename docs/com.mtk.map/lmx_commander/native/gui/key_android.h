#ifndef NC_KEY_ANDROID_H
#define NC_KEY_ANDROID_H
#include <jni.h>
#include <stdarg.h>

/* Android exposes keyboard subtypes, not the private key grid of an IME.
   Read the active subtype first, then the enabled ones in system order.
   A missing method or an inaccessible IME must not poison later JNI calls. */
static int nc_ime_error(JNIEnv *env) {
    if (!(*env)->ExceptionCheck(env)) return 0;
    (*env)->ExceptionClear(env);
    return 1;
}
static jobject nc_ime_get(JNIEnv *env,jobject obj,const char *name,const char *sig,...) {
    if (!obj) return NULL;
    jclass cls=(*env)->GetObjectClass(env,obj);
    if (nc_ime_error(env) || !cls) return NULL;
    jmethodID id=(*env)->GetMethodID(env,cls,name,sig);
    (*env)->DeleteLocalRef(env,cls);
    if (nc_ime_error(env) || !id) return NULL;
    va_list ap;
    va_start(ap,sig);
    jobject value=(*env)->CallObjectMethodV(env,obj,id,ap);
    va_end(ap);
    return nc_ime_error(env)?NULL:value;
}
static int nc_ime_string(JNIEnv *env,jobject obj,const char *name,char *buf,size_t cap) {
    jstring str=(jstring)nc_ime_get(env,obj,name,"()Ljava/lang/String;");
    if (!str) return 0;
    const char *s=(*env)->GetStringUTFChars(env,str,NULL);
    int ok=0;
    if (!nc_ime_error(env) && s) {
        size_t n=strlen(s);
        if (n && n<cap) { memcpy(buf,s,n+1); ok=1; }
        (*env)->ReleaseStringUTFChars(env,str,s);
    }
    (*env)->DeleteLocalRef(env,str);
    return ok;
}
static void nc_ime_subtype(JNIEnv *env,jobject subtype) {
    char mode[32],tag[96];
    if (!nc_ime_string(env,subtype,"getMode",mode,sizeof mode) || strcmp(mode,"keyboard")) return;
    if ((SDL_GetAndroidSDKVersion()<24 || !nc_ime_string(env,subtype,"getLanguageTag",tag,sizeof tag)
         || !strcmp(tag,"und")) && !nc_ime_string(env,subtype,"getLocale",tag,sizeof tag)) return;
    for (char *p=tag;*p;++p) {
        if (*p=='_') *p='-';
        if (!((*p>='a' && *p<='z') || (*p>='A' && *p<='Z') ||
              (*p>='0' && *p<='9') || *p=='-')) return;
    }
    if (strcmp(tag,"und")) nc_add_layout(tag);
}
static jint nc_ime_count(JNIEnv *env,jobject list,jmethodID size) {
    if (!list) return 0;
    jint n=(*env)->CallIntMethod(env,list,size);
    return nc_ime_error(env)?0:n;
}
static void nc_import_android(void) {
    JNIEnv *env=(JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || (*env)->ExceptionCheck(env)) return;
    if ((*env)->PushLocalFrame(env,32)<0) { nc_ime_error(env); return; }
    jobject activity=(jobject)SDL_GetAndroidActivity();
    if (nc_ime_error(env) || !activity) goto done;
    jstring name=(*env)->NewStringUTF(env,"input_method");
    if (nc_ime_error(env) || !name) goto done;
    jobject imm=nc_ime_get(env,activity,"getSystemService","(Ljava/lang/String;)Ljava/lang/Object;",name);
    if (!imm) goto done;
    nc_ime_subtype(env,nc_ime_get(env,imm,"getCurrentInputMethodSubtype",
                                  "()Landroid/view/inputmethod/InputMethodSubtype;"));
    jclass list=(*env)->FindClass(env,"java/util/List");
    if (nc_ime_error(env) || !list) goto done;
    jmethodID size=(*env)->GetMethodID(env,list,"size","()I");
    if (nc_ime_error(env) || !size) goto done;
    jobject imes=nc_ime_get(env,imm,"getEnabledInputMethodList","()Ljava/util/List;");
    jint n=nc_ime_count(env,imes,size);
    /* A null InputMethodInfo queries the selected IME even when enumeration
       of other IMEs isn't available. Include implicitly enabled subtypes. */
    for (jint i=0;i<(n?n:1);++i) {
        jobject ime=n?nc_ime_get(env,imes,"get","(I)Ljava/lang/Object;",i):NULL;
        if (n && !ime) continue;
        jobject types=nc_ime_get(env,imm,"getEnabledInputMethodSubtypeList",
            "(Landroid/view/inputmethod/InputMethodInfo;Z)Ljava/util/List;",ime,JNI_TRUE);
        if (ime) (*env)->DeleteLocalRef(env,ime);
        jint count=nc_ime_count(env,types,size);
        for (jint j=0;j<count;++j) {
            jobject sub=nc_ime_get(env,types,"get","(I)Ljava/lang/Object;",j);
            if (sub) {
                nc_ime_subtype(env,sub);
                (*env)->DeleteLocalRef(env,sub);
            }
        }
        if (types) (*env)->DeleteLocalRef(env,types);
    }
done:
    (*env)->PopLocalFrame(env,NULL);
}
#endif
