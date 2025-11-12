package openbackup.hci.protection.access.util;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import lombok.extern.slf4j.Slf4j;
import org.apache.http.HttpResponse;
import org.apache.http.client.methods.HttpGet;
import org.apache.http.client.methods.HttpPost;
import org.apache.http.conn.ssl.NoopHostnameVerifier;
import org.apache.http.entity.StringEntity;
import org.apache.http.impl.client.CloseableHttpClient;
import org.apache.http.impl.client.HttpClients;
import org.apache.http.ssl.SSLContextBuilder;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.TimeZone;

@Slf4j
public class EC2RequestTool {
    private static final String REGION = "cn-south-1";
    private static final String SERVICE = "open-api";
    private static final String ALGORITHM = "AWS4-HMAC-SHA256";

    public static void main(String[] args) throws Exception {
        String result = sendRequest(
                "15b791c0cdd149be88a06e2c0ed95f12",
                "acfbcb03077544b78560694e0aaa0872",
                "172.16.42.30",
                4430,
                "/janus/20180725/system/version",
                "GET",
                ""
        );
        System.out.println("\n请求结果:\n" + result);
    }

    public static String sendRequest(String accessKey, String secretKey,
                                     String ip, int port, String path,
                                     String method, String body) throws Exception {

        String url = "https://" + ip + ":" + port + path;

        // ---------- 时间 ----------
        SimpleDateFormat amzDateFormat = new SimpleDateFormat("yyyyMMdd'T'HHmmss'Z'");
        SimpleDateFormat dateStampFormat = new SimpleDateFormat("yyyyMMdd");
        amzDateFormat.setTimeZone(TimeZone.getTimeZone("UTC"));
        dateStampFormat.setTimeZone(TimeZone.getTimeZone("UTC"));
        Date now = new Date();
        String amzDate = amzDateFormat.format(now);
        String dateStamp = dateStampFormat.format(now);

        // ---------- Canonical Request ----------
        URI uri = new URI(url);
        String canonicalUri = uri.getPath();
        String canonicalQueryString = "";
        String canonicalHeaders = "x-amz-date:" + amzDate + "\n";
        String signedHeaders = "x-amz-date";
        String payloadHash = sha256Hex(body);

        String canonicalRequest = method + "\n" +
                canonicalUri + "\n" +
                canonicalQueryString + "\n" +
                canonicalHeaders + "\n" +
                signedHeaders + "\n" +
                payloadHash;

        // ---------- String to Sign ----------
        String credentialScope = dateStamp + "/" + REGION + "/" + SERVICE + "/aws4_request";
        String stringToSign = ALGORITHM + "\n" +
                amzDate + "\n" +
                credentialScope + "\n" +
                sha256Hex(canonicalRequest);

        // ---------- 签名 key ----------
        byte[] signingKey = getSignatureKey(secretKey, dateStamp, REGION, SERVICE);

        // ---------- 计算签名 ----------
        String signature = hmacSHA256Hex(stringToSign.getBytes(StandardCharsets.UTF_8), signingKey);

        // ---------- Authorization Header ----------
        String authorizationHeader = ALGORITHM + " " +
                "Credential=" + accessKey + "/" + credentialScope + ", " +
                "SignedHeaders=" + signedHeaders + ", " +
                "Signature=" + signature;

        System.out.println("Authorization: " + authorizationHeader);
        System.out.println("X-Amz-Date: " + amzDate);

        // ---------- HttpClient ----------
        CloseableHttpClient client = HttpClients.custom()
                .setSSLContext(new SSLContextBuilder().loadTrustMaterial(null, (x, y) -> true).build())
                .setSSLHostnameVerifier(NoopHostnameVerifier.INSTANCE)
                .build();

        HttpResponse response;
        if ("POST".equalsIgnoreCase(method)) {
            HttpPost post = new HttpPost(url);
            post.setHeader("Authorization", authorizationHeader);
            post.setHeader("X-Amz-Date", amzDate);
            post.setHeader("Cookie", "aCMPAuthToken=fixed-token-for-test");
            post.setEntity(new StringEntity(body, StandardCharsets.UTF_8));
            response = client.execute(post);
        } else {
            HttpGet get = new HttpGet(url);
            get.setHeader("Authorization", authorizationHeader);
            get.setHeader("X-Amz-Date", amzDate);
            get.setHeader("Cookie", "aCMPAuthToken=fixed-token-for-test");
            response = client.execute(get);
        }

        return readInputStream(response.getEntity().getContent());
    }
    public static String sendRequestAndGetVersion(String accessKey, String secretKey,
                                     String ip, int port, String path,
                                     String method, String body) throws Exception {
        String result = sendRequest(
                accessKey,
                secretKey,
                ip,
                port,
                path,
                method,
                body
        );
        JSONObject obj = JSON.parseObject(result);
        try {
            String buildVersion = obj.getJSONObject("data").getString("build_version");
            log.info("build_version = " + buildVersion);
            return buildVersion;
        }catch (Exception e){
            log.error("sendRequestAndGetVersion error,result:{}",result);
            return "";
        }
    }
    private static String readInputStream(InputStream is) throws Exception {
        ByteArrayOutputStream baos = new ByteArrayOutputStream();
        byte[] buffer = new byte[1024];
        int len;
        while ((len = is.read(buffer)) != -1) {
            baos.write(buffer, 0, len);
        }
        return new String(baos.toByteArray(), StandardCharsets.UTF_8);
    }

    private static String sha256Hex(String s) throws Exception {
        MessageDigest md = MessageDigest.getInstance("SHA-256");
        byte[] digest = md.digest(s.getBytes(StandardCharsets.UTF_8));
        StringBuilder sb = new StringBuilder();
        for (byte b : digest) sb.append(String.format("%02x", b));
        return sb.toString();
    }

    private static byte[] hmacSHA256(byte[] data, byte[] key) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(key, "HmacSHA256"));
        return mac.doFinal(data);
    }

    private static String hmacSHA256Hex(byte[] data, byte[] key) throws Exception {
        byte[] h = hmacSHA256(data, key);
        StringBuilder sb = new StringBuilder();
        for (byte b : h) sb.append(String.format("%02x", b));
        return sb.toString();
    }

    private static byte[] getSignatureKey(String key, String dateStamp, String regionName, String serviceName) throws Exception {
        byte[] kDate = hmacSHA256(dateStamp.getBytes(StandardCharsets.UTF_8), ("AWS4" + key).getBytes(StandardCharsets.UTF_8));
        byte[] kRegion = hmacSHA256(regionName.getBytes(StandardCharsets.UTF_8), kDate);
        byte[] kService = hmacSHA256(serviceName.getBytes(StandardCharsets.UTF_8), kRegion);
        return hmacSHA256("aws4_request".getBytes(StandardCharsets.UTF_8), kService);
    }
}
