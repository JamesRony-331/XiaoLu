
package com.working.demo.exception;

public class TokenException extends RuntimeException {
    private Integer code;

    private String message;
    public TokenException(String message, Throwable e) {
        super(message, e);
        this.message = message;
    }

    public TokenException(String message) {
        super(message);
        this.message = message;
    }

    public TokenException(Throwable e) {
        super(e);
    }

    public Integer getCode() {
        return code;
    }

    @Override
    public String getMessage() {
        return message;
    }

    /**
     * 重写fillInStackTrace 业务异常不需要堆栈信息，提高效率.
     */
    @Override
    public Throwable fillInStackTrace() {
        return this;
    }

}
